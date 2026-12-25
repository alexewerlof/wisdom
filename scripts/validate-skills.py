#!/usr/bin/env python3
"""Central static quality validator for the wisdom Agent Skills monorepo.

Enforces deterministic quality invariants across all skills under skills/,
domain-scoped shared references under _shared/, README.md catalog parity,
stray SKILL.md hygiene, and optional eval suite integrity.

Usage:
  ./scripts/validate-skills.py
  ./scripts/validate-skills.py --strict
  ./scripts/validate-skills.py --skill decision-record
  ./scripts/validate-skills.py --json
"""

from __future__ import annotations

import argparse
import ast
import filecmp
import json
import os
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    print(
        "Error: PyYAML is required (python3 -m pip install pyyaml).",
        file=sys.stderr,
    )
    sys.exit(2)


ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}

SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.DOTALL)
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
# Detects accidental spaces inserted when YAML folded scalars wrap after '-' or '/'
# while ignoring legitimate suspended hyphens like "software- and data-driven".
WRAP_ARTIFACT_RE = re.compile(
    r"(?:[A-Za-z]/ [A-Za-z])|(?:[A-Za-z]- (?!and\b|or\b|to\b)[A-Za-z])"
)
TRIGGER_HINT_RE = re.compile(
    r"\b(use this skill|use when|when the user|when [a-z]+ing)\b", re.IGNORECASE
)


@dataclass
class Issue:
    severity: str  # "error" | "warning"
    code: str
    path: str
    message: str


def gfm_slug(heading_text: str) -> str:
    """Compute a GitHub-Flavored Markdown heading anchor slug."""
    # Strip markdown formatting characters (inline links, emphasis, code ticks)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading_text)
    text = text.replace("`", "").replace("*", "").replace("_", "")
    # Strip trailing closing hashes (e.g. "## Title ##")
    text = re.sub(r"\s+#+\s*$", "", text).strip().lower()
    # Keep unicode letters/numbers, spaces, and hyphens; drop punctuation/symbols
    cleaned_chars: list[str] = []
    for ch in text:
        if ch in (" ", "-"):
            cleaned_chars.append(ch)
        else:
            cat = unicodedata.category(ch)
            if cat.startswith(("L", "N")):
                cleaned_chars.append(ch)
    cleaned = "".join(cleaned_chars)
    # GFM converts each space directly to '-' (preserving double '--' from ' & ')
    return cleaned.replace(" ", "-")


def extract_heading_slugs(markdown_text: str) -> set[str]:
    """Extract all GFM heading slugs from a Markdown document (outside code fences)."""
    body = FENCED_CODE_RE.sub("", markdown_text)
    counts: dict[str, int] = {}
    slugs: set[str] = set()
    for match in HEADING_RE.finditer(body):
        base = gfm_slug(match.group(2))
        if not base:
            continue
        idx = counts.get(base, 0)
        counts[base] = idx + 1
        slugs.add(base if idx == 0 else f"{base}-{idx}")
    return slugs


def extract_markdown_links(markdown_text: str) -> list[str]:
    """Extract markdown link targets outside fenced and inline code blocks."""
    cleaned = FENCED_CODE_RE.sub("", markdown_text)
    cleaned = INLINE_CODE_RE.sub("", cleaned)
    return [m.group(1) for m in MD_LINK_RE.finditer(cleaned)]


def parse_domain_skills(sync_script: Path) -> dict[str, list[str]]:
    """Parse DOMAIN_SKILLS mapping from scripts/sync-shared.sh."""
    text = sync_script.read_text(encoding="utf-8")
    block_match = re.search(
        r"declare\s+-A\s+DOMAIN_SKILLS=\((.*?)\)", text, re.DOTALL
    )
    if not block_match:
        return {}
    mapping: dict[str, list[str]] = {}
    for m in re.finditer(r'\["([^"]+)"\]="([^"]+)"', block_match.group(1)):
        mapping[m.group(1)] = m.group(2).split()
    return mapping


def validate_skill(
    repo_root: Path,
    skill_dir: Path,
    args: argparse.Namespace,
    issues: list[Issue],
    descriptions: dict[str, str],
) -> dict[str, Any]:
    skill_name = skill_dir.name
    rel_skill = skill_dir.relative_to(repo_root).as_posix()
    stats: dict[str, Any] = {
        "name": skill_name,
        "skill_md_lines": 0,
        "skill_md_bytes": 0,
        "description_chars": 0,
        "reference_files": 0,
        "max_ref_lines": 0,
    }

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        issues.append(
            Issue("error", "MISSING_SKILL_MD", rel_skill, "Missing required SKILL.md")
        )
        return stats

    # Walk all files under skill_dir: check symlinks, hidden/unexpected files, UTF-8, emptiness
    all_files: list[Path] = []
    ref_files: list[Path] = []
    json_files: list[Path] = []
    script_files: list[Path] = []
    refs_dir = skill_dir / "references"
    scripts_dir = skill_dir / "scripts"

    if not refs_dir.is_dir():
        issues.append(
            Issue(
                "error",
                "MISSING_REFERENCES_DIR",
                rel_skill,
                "Missing references/ directory (required by repo skill anatomy)",
            )
        )

    for root, dirs, files in os.walk(skill_dir, followlinks=False):
        root_path = Path(root)
        for d in dirs:
            dp = root_path / d
            if dp.is_symlink():
                issues.append(
                    Issue(
                        "error",
                        "SYMLINK_FORBIDDEN",
                        dp.relative_to(repo_root).as_posix(),
                        "Symlinks are forbidden under skills/ (breaks Windows & single-skill installs)",
                    )
                )
        for f in sorted(files):
            fp = root_path / f
            rel_fp = fp.relative_to(repo_root).as_posix()
            if fp.is_symlink():
                issues.append(
                    Issue(
                        "error",
                        "SYMLINK_FORBIDDEN",
                        rel_fp,
                        "Symlinks are forbidden under skills/ (breaks Windows & single-skill installs)",
                    )
                )
                continue
            if (
                not f.startswith(".")
                and fp.suffix.lower() == ".py"
                and scripts_dir in fp.parents
            ):
                script_files.append(fp)
                continue
            if (
                not f.startswith(".")
                and fp.suffix.lower() == ".json"
                and refs_dir in fp.parents
            ):
                json_files.append(fp)
                continue
            if f.startswith(".") or fp.suffix.lower() != ".md":
                issues.append(
                    Issue(
                        "warning",
                        "UNEXPECTED_FILE",
                        rel_fp,
                        f"Unexpected non-markdown or hidden file inside skill: {f}",
                    )
                )
                continue
            all_files.append(fp)
            if refs_dir in fp.parents:
                ref_files.append(fp)

    for jp in json_files:
        rel_jp = jp.relative_to(repo_root).as_posix()
        try:
            json_src = jp.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            issues.append(
                Issue("error", "INVALID_UTF8", rel_jp, f"JSON file is not valid UTF-8: {exc}")
            )
            continue
        if not json_src.strip():
            issues.append(Issue("error", "EMPTY_FILE", rel_jp, "JSON file is empty"))
            continue
        try:
            json.loads(json_src)
        except json.JSONDecodeError as exc:
            issues.append(
                Issue("error", "INVALID_JSON", rel_jp, f"Invalid JSON: {exc}")
            )

    for sp in script_files:
        rel_sp = sp.relative_to(repo_root).as_posix()
        try:
            script_src = sp.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            issues.append(
                Issue("error", "INVALID_UTF8", rel_sp, f"Script is not valid UTF-8: {exc}")
            )
            continue
        if not script_src.strip():
            issues.append(Issue("error", "EMPTY_FILE", rel_sp, "Python script is empty"))
            continue
        try:
            ast.parse(script_src, filename=rel_sp)
        except SyntaxError as exc:
            issues.append(
                Issue(
                    "error",
                    "INVALID_PYTHON_SYNTAX",
                    rel_sp,
                    f"Python syntax error on line {exc.lineno}: {exc.msg}",
                )
            )

    rubric_path = refs_dir / "rubric.md"
    if not rubric_path.is_file():
        issues.append(
            Issue(
                "error",
                "MISSING_RUBRIC",
                f"{rel_skill}/references/rubric.md",
                "Missing references/rubric.md (required across all wisdom skills)",
            )
        )

    # Read and validate SKILL.md
    try:
        skill_text = skill_md.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        issues.append(
            Issue(
                "error",
                "INVALID_UTF8",
                f"{rel_skill}/SKILL.md",
                f"File is not valid UTF-8: {exc}",
            )
        )
        return stats

    skill_lines = skill_text.splitlines()
    skill_bytes = len(skill_text.encode("utf-8"))
    skill_est_tok = len(skill_text) // 4
    stats["skill_md_lines"] = len(skill_lines)
    stats["skill_md_bytes"] = skill_bytes
    stats["skill_md_est_tokens"] = skill_est_tok

    if len(skill_lines) > args.max_skill_lines:
        issues.append(
            Issue(
                "error",
                "SKILL_TOO_LONG",
                f"{rel_skill}/SKILL.md",
                f"SKILL.md is {len(skill_lines)} lines (limit: {args.max_skill_lines})",
            )
        )
    elif len(skill_lines) > args.warn_skill_lines:
        issues.append(
            Issue(
                "warning",
                "SKILL_LONG_WARNING",
                f"{rel_skill}/SKILL.md",
                f"SKILL.md is {len(skill_lines)} lines (recommended <= {args.warn_skill_lines})",
            )
        )

    if skill_est_tok > args.warn_skill_tokens:
        issues.append(
            Issue(
                "warning",
                "SKILL_TOKENS_HIGH",
                f"{rel_skill}/SKILL.md",
                f"SKILL.md is ~{skill_est_tok} est. tokens (SLM budget <= {args.warn_skill_tokens})",
            )
        )
    elif skill_est_tok < args.min_skill_tokens:
        issues.append(
            Issue(
                "warning",
                "SKILL_TOKENS_LOW",
                f"{rel_skill}/SKILL.md",
                f"SKILL.md is ~{skill_est_tok} est. tokens (too thin for SLMs; recommended >= {args.min_skill_tokens})",
            )
        )

    if skill_bytes > args.max_skill_bytes:
        issues.append(
            Issue(
                "error",
                "SKILL_BYTES_LIMIT",
                f"{rel_skill}/SKILL.md",
                f"SKILL.md is {skill_bytes} bytes (limit: {args.max_skill_bytes})",
            )
        )

    fm_match = FRONTMATTER_RE.match(skill_text)
    if not fm_match:
        issues.append(
            Issue(
                "error",
                "MISSING_FRONTMATTER",
                f"{rel_skill}/SKILL.md",
                "SKILL.md must begin with valid YAML frontmatter delimited by ---",
            )
        )
    else:
        try:
            fm = yaml.safe_load(fm_match.group(1))
        except yaml.YAMLError as exc:
            issues.append(
                Issue(
                    "error",
                    "INVALID_YAML",
                    f"{rel_skill}/SKILL.md",
                    f"Invalid YAML frontmatter: {exc}",
                )
            )
            fm = None

        if not isinstance(fm, dict):
            issues.append(
                Issue(
                    "error",
                    "INVALID_FRONTMATTER_TYPE",
                    f"{rel_skill}/SKILL.md",
                    "YAML frontmatter must parse as a mapping",
                )
            )
        else:
            unknown_keys = set(fm.keys()) - ALLOWED_FRONTMATTER_KEYS
            if unknown_keys:
                issues.append(
                    Issue(
                        "error",
                        "UNKNOWN_FRONTMATTER_KEY",
                        f"{rel_skill}/SKILL.md",
                        f"Unknown frontmatter keys: {sorted(unknown_keys)}",
                    )
                )

            name_val = fm.get("name")
            if not isinstance(name_val, str) or not name_val.strip():
                issues.append(
                    Issue(
                        "error",
                        "MISSING_NAME",
                        f"{rel_skill}/SKILL.md",
                        "Frontmatter 'name' must be a non-empty string",
                    )
                )
            else:
                if name_val != skill_name:
                    issues.append(
                        Issue(
                            "error",
                            "NAME_DIR_MISMATCH",
                            f"{rel_skill}/SKILL.md",
                            f"Frontmatter name '{name_val}' does not match directory '{skill_name}'",
                        )
                    )
                if not SKILL_NAME_RE.match(name_val) or len(name_val) > 64:
                    issues.append(
                        Issue(
                            "error",
                            "INVALID_SKILL_NAME",
                            f"{rel_skill}/SKILL.md",
                            f"Skill name '{name_val}' must be lowercase kebab-case (<= 64 chars)",
                        )
                    )

            desc_val = fm.get("description")
            if not isinstance(desc_val, str) or not desc_val.strip():
                issues.append(
                    Issue(
                        "error",
                        "MISSING_DESCRIPTION",
                        f"{rel_skill}/SKILL.md",
                        "Frontmatter 'description' must be a non-empty string",
                    )
                )
            else:
                desc_clean = desc_val.strip()
                stats["description_chars"] = len(desc_clean)
                if len(desc_clean) > args.max_desc_chars:
                    issues.append(
                        Issue(
                            "error",
                            "DESCRIPTION_TOO_LONG",
                            f"{rel_skill}/SKILL.md",
                            f"Description is {len(desc_clean)} chars (limit: {args.max_desc_chars})",
                        )
                    )
                elif len(desc_clean) > args.warn_desc_chars:
                    issues.append(
                        Issue(
                            "warning",
                            "DESCRIPTION_LONG_SLM",
                            f"{rel_skill}/SKILL.md",
                            f"Description is {len(desc_clean)} chars (SLM catalog budget <= {args.warn_desc_chars})",
                        )
                    )
                elif len(desc_clean) < args.min_desc_chars:
                    issues.append(
                        Issue(
                            "warning",
                            "DESCRIPTION_TOO_SHORT",
                            f"{rel_skill}/SKILL.md",
                            f"Description is only {len(desc_clean)} chars (recommended >= {args.min_desc_chars})",
                        )
                    )
                if not TRIGGER_HINT_RE.search(desc_clean):
                    issues.append(
                        Issue(
                            "warning",
                            "MISSING_TRIGGER_GUIDANCE",
                            f"{rel_skill}/SKILL.md",
                            "Description should state explicitly when to use this skill",
                        )
                    )
                wrap_hits = WRAP_ARTIFACT_RE.findall(desc_clean)
                if wrap_hits:
                    issues.append(
                        Issue(
                            "warning",
                            "YAML_WRAP_ARTIFACT",
                            f"{rel_skill}/SKILL.md",
                            f"Possible YAML line-wrap space artifact in description: {wrap_hits}",
                        )
                    )
                if desc_clean in descriptions:
                    issues.append(
                        Issue(
                            "error",
                            "DUPLICATE_DESCRIPTION",
                            f"{rel_skill}/SKILL.md",
                            f"Duplicate description matches skill '{descriptions[desc_clean]}'",
                        )
                    )
                else:
                    descriptions[desc_clean] = skill_name

        body_after_fm = skill_text[fm_match.end() :].strip()
        if not body_after_fm:
            issues.append(
                Issue(
                    "error",
                    "EMPTY_SKILL_BODY",
                    f"{rel_skill}/SKILL.md",
                    "SKILL.md has no Markdown body after frontmatter",
                )
            )
        elif not re.search(r"^#\s+\S", body_after_fm, re.MULTILINE):
            issues.append(
                Issue(
                    "warning",
                    "MISSING_H1",
                    f"{rel_skill}/SKILL.md",
                    "SKILL.md body should include an H1 title heading",
                )
            )

    # Read all markdown files and precompute heading slugs
    file_texts: dict[Path, str] = {}
    file_slugs: dict[Path, set[str]] = {}
    for fp in all_files:
        try:
            content = fp.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            issues.append(
                Issue(
                    "error",
                    "INVALID_UTF8",
                    fp.relative_to(repo_root).as_posix(),
                    f"File is not valid UTF-8: {exc}",
                )
            )
            continue
        if not content.strip():
            issues.append(
                Issue(
                    "error",
                    "EMPTY_FILE",
                    fp.relative_to(repo_root).as_posix(),
                    "Markdown file is empty",
                )
            )
            continue
        file_texts[fp] = content
        file_slugs[fp.resolve()] = extract_heading_slugs(content)

        if fp != skill_md:
            line_count = len(content.splitlines())
            ref_est_tok = len(content) // 4
            stats["max_ref_lines"] = max(stats["max_ref_lines"], line_count)
            stats["max_ref_est_tokens"] = max(stats.get("max_ref_est_tokens", 0), ref_est_tok)
            rel_fp = fp.relative_to(repo_root).as_posix()
            if line_count > args.max_ref_lines:
                issues.append(
                    Issue(
                        "error",
                        "REF_TOO_LONG",
                        rel_fp,
                        f"Reference file is {line_count} lines (limit: {args.max_ref_lines})",
                    )
                )
            elif line_count > args.warn_ref_lines:
                issues.append(
                    Issue(
                        "warning",
                        "REF_LONG_WARNING",
                        rel_fp,
                        f"Reference file is {line_count} lines (recommended <= {args.warn_ref_lines})",
                    )
                )
            if ref_est_tok > args.warn_ref_tokens:
                issues.append(
                    Issue(
                        "warning",
                        "REF_TOKENS_HIGH",
                        rel_fp,
                        f"Reference file is ~{ref_est_tok} est. tokens (SLM clipping budget <= {args.warn_ref_tokens})",
                    )
                )
            elif ref_est_tok < args.min_ref_tokens:
                issues.append(
                    Issue(
                        "warning",
                        "REF_TOKENS_LOW",
                        rel_fp,
                        f"Reference file is ~{ref_est_tok} est. tokens (over-fragmented for SLMs; consider consolidating, recommended >= {args.min_ref_tokens})",
                    )
                )

    stats["reference_files"] = len(ref_files)

    # Check that Reference Library includes ~tok size hints for SLM surgical reads
    if ref_files and not re.search(r"~\d[\d,]*\s*tok", file_texts.get(skill_md, "")):
        issues.append(
            Issue(
                "warning",
                "MISSING_REF_TOKEN_HINTS",
                f"{rel_skill}/SKILL.md",
                "Reference Library table should include ~NNN tok size hints so SLMs can budget reads",
            )
        )

    # Check that every reference file is explicitly linked from SKILL.md
    skill_links = extract_markdown_links(file_texts.get(skill_md, ""))
    linked_targets_from_skill_md: set[Path] = set()
    for raw_link in skill_links:
        if raw_link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = raw_link.split("#", 1)[0]
        if path_part:
            linked_targets_from_skill_md.add((skill_md.parent / path_part).resolve())

    for ref_fp in ref_files:
        if ref_fp.resolve() not in linked_targets_from_skill_md:
            issues.append(
                Issue(
                    "error",
                    "UNREFERENCED_FILE",
                    ref_fp.relative_to(repo_root).as_posix(),
                    f"Reference file is not linked from {rel_skill}/SKILL.md",
                )
            )

    # Validate all internal relative links & heading anchors in SKILL.md and references
    skill_root_resolved = skill_dir.resolve()
    for fp, content in file_texts.items():
        rel_fp = fp.relative_to(repo_root).as_posix()
        for raw_link in extract_markdown_links(content):
            if raw_link.startswith(("http://", "https://", "mailto:")):
                continue
            if "#" in raw_link:
                path_part, anchor = raw_link.split("#", 1)
            else:
                path_part, anchor = raw_link, None

            target = (fp.parent / path_part).resolve() if path_part else fp.resolve()

            # Enforce self-containment: relative links must not escape skills/<name>/
            try:
                target.relative_to(skill_root_resolved)
            except ValueError:
                issues.append(
                    Issue(
                        "error",
                        "LINK_ESCAPES_SKILL",
                        rel_fp,
                        f"Relative link '{raw_link}' points outside {rel_skill}/ (breaks single-skill installs)",
                    )
                )
                continue

            if not target.exists():
                issues.append(
                    Issue(
                        "error",
                        "BROKEN_LINK",
                        rel_fp,
                        f"Broken relative link '{raw_link}'",
                    )
                )
                continue

            if anchor is not None and anchor != "":
                target_slugs = file_slugs.get(target)
                if target_slugs is not None and anchor not in target_slugs:
                    issues.append(
                        Issue(
                            "error",
                            "BROKEN_ANCHOR",
                            rel_fp,
                            f"Anchor '#{anchor}' in link '{raw_link}' does not match any heading in target",
                        )
                    )

    return stats


def validate_shared_sync(repo_root: Path, issues: list[Issue]) -> None:
    sync_script = repo_root / "scripts" / "sync-shared.sh"
    shared_dir = repo_root / "_shared"
    skills_dir = repo_root / "skills"

    if not sync_script.is_file():
        issues.append(
            Issue(
                "error",
                "MISSING_SYNC_SCRIPT",
                "scripts/sync-shared.sh",
                "Missing scripts/sync-shared.sh",
            )
        )
        return

    domain_skills = parse_domain_skills(sync_script)
    if not domain_skills:
        issues.append(
            Issue(
                "error",
                "SYNC_PARSE_ERROR",
                "scripts/sync-shared.sh",
                "Could not parse DOMAIN_SKILLS from scripts/sync-shared.sh",
            )
        )
        return

    # Check every _shared/<domain> folder is mapped and non-empty
    if shared_dir.is_dir():
        for dom_dir in sorted(p for p in shared_dir.iterdir() if p.is_dir()):
            if dom_dir.name not in domain_skills:
                issues.append(
                    Issue(
                        "error",
                        "UNMAPPED_SHARED_DOMAIN",
                        dom_dir.relative_to(repo_root).as_posix(),
                        f"Shared domain '{dom_dir.name}' is not listed in DOMAIN_SKILLS",
                    )
                )
            if not list(dom_dir.glob("*.md")):
                issues.append(
                    Issue(
                        "warning",
                        "EMPTY_SHARED_DOMAIN",
                        dom_dir.relative_to(repo_root).as_posix(),
                        f"Shared domain '{dom_dir.name}' contains no .md files",
                    )
                )

    seen_skills: dict[str, str] = {}
    for domain, skill_names in domain_skills.items():
        dom_dir = shared_dir / domain
        if not dom_dir.is_dir():
            issues.append(
                Issue(
                    "error",
                    "MISSING_SHARED_DOMAIN",
                    f"_shared/{domain}",
                    f"Registered domain '{domain}' missing from _shared/",
                )
            )
            continue
        shared_files = sorted(
            [p for p in dom_dir.iterdir() if p.is_file() and p.suffix.lower() in {".md", ".json"}]
        )
        for skill_name in skill_names:
            if skill_name in seen_skills:
                issues.append(
                    Issue(
                        "error",
                        "DUPLICATE_DOMAIN_REGISTRATION",
                        "scripts/sync-shared.sh",
                        f"Skill '{skill_name}' registered in multiple domains: '{seen_skills[skill_name]}' and '{domain}'",
                    )
                )
            seen_skills[skill_name] = domain
            skill_dir = skills_dir / skill_name
            if not skill_dir.is_dir():
                issues.append(
                    Issue(
                        "error",
                        "MISSING_REGISTERED_SKILL",
                        f"skills/{skill_name}",
                        f"Skill '{skill_name}' listed in scripts/sync-shared.sh does not exist",
                    )
                )
                continue
            for src in shared_files:
                dest = skill_dir / "references" / src.name
                if not dest.is_file() or not filecmp.cmp(src, dest, shallow=False):
                    issues.append(
                        Issue(
                            "error",
                            "SHARED_DRIFT",
                            f"skills/{skill_name}/references/{src.name}",
                            f"Differs from _shared/{domain}/{src.name} (run ./scripts/sync-shared.sh)",
                        )
                    )

    for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        if skill_dir.name not in seen_skills:
            issues.append(
                Issue(
                    "error",
                    "UNREGISTERED_SKILL",
                    f"skills/{skill_dir.name}",
                    "Skill is not registered in DOMAIN_SKILLS in scripts/sync-shared.sh",
                )
            )


def validate_readme(repo_root: Path, actual_skills: set[str], issues: list[Issue]) -> None:
    readme_path = repo_root / "README.md"
    if not readme_path.is_file():
        issues.append(Issue("error", "MISSING_README", "README.md", "Missing README.md"))
        return

    text = readme_path.read_text(encoding="utf-8")
    linked_skills = set(re.findall(r"\./skills/([^/]+)/SKILL\.md", text))

    for missing in sorted(actual_skills - linked_skills):
        issues.append(
            Issue(
                "error",
                "README_MISSING_SKILL",
                "README.md",
                f"Skill '{missing}' exists under skills/ but is not linked in README.md",
            )
        )
    for dead in sorted(linked_skills - actual_skills):
        issues.append(
            Issue(
                "error",
                "README_DEAD_SKILL_LINK",
                "README.md",
                f"README.md links to non-existent skill './skills/{dead}/SKILL.md'",
            )
        )

    count_match = re.search(r"\((\d+)\s+skills\s+across\s+(\d+)\s+pillars\)", text)
    if count_match:
        stated_skills = int(count_match.group(1))
        stated_pillars = int(count_match.group(2))
        shared_dir = repo_root / "_shared"
        actual_pillars = (
            len([p for p in shared_dir.iterdir() if p.is_dir()])
            if shared_dir.is_dir()
            else 0
        )
        if stated_skills != len(actual_skills):
            issues.append(
                Issue(
                    "error",
                    "README_SKILL_COUNT_MISMATCH",
                    "README.md",
                    f"README states {stated_skills} skills, but skills/ contains {len(actual_skills)}",
                )
            )
        if actual_pillars and stated_pillars != actual_pillars:
            issues.append(
                Issue(
                    "error",
                    "README_PILLAR_COUNT_MISMATCH",
                    "README.md",
                    f"README states {stated_pillars} pillars, but _shared/ contains {actual_pillars}",
                )
            )


def validate_stray_skills(repo_root: Path, issues: list[Issue]) -> None:
    skip_dirs = {".git", "node_modules", "skills", "evals"}
    for root, dirs, files in os.walk(repo_root):
        rel_root = Path(root).relative_to(repo_root)
        if rel_root.parts and rel_root.parts[0] in skip_dirs:
            dirs[:] = []
            continue
        if "SKILL.md" in files:
            stray = (Path(root) / "SKILL.md").relative_to(repo_root).as_posix()
            issues.append(
                Issue(
                    "warning",
                    "STRAY_SKILL_MD",
                    stray,
                    "SKILL.md found outside skills/; recursive skill installers may index stale duplicates",
                )
            )


def validate_evals(repo_root: Path, actual_skills: set[str], issues: list[Issue]) -> None:
    evals_dir = repo_root / "evals"
    if not evals_dir.is_dir():
        return

    trigger_file = evals_dir / "trigger_cases.yaml"
    if trigger_file.is_file():
        try:
            data = yaml.safe_load(trigger_file.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            issues.append(
                Issue("error", "INVALID_EVAL_YAML", "evals/trigger_cases.yaml", str(exc))
            )
            data = None
        if isinstance(data, dict) and isinstance(data.get("cases"), list):
            covered: set[str] = set()
            seen_ids: set[str] = set()
            for idx, case in enumerate(data["cases"]):
                cid = case.get("id", f"index-{idx}")
                if cid in seen_ids:
                    issues.append(
                        Issue(
                            "error",
                            "DUPLICATE_EVAL_ID",
                            "evals/trigger_cases.yaml",
                            f"Duplicate trigger case id: '{cid}'",
                        )
                    )
                seen_ids.add(cid)
                exp = case.get("expected")
                acc = case.get("acceptable", [])
                if exp is None or not case.get("prompt"):
                    issues.append(
                        Issue(
                            "error",
                            "INVALID_TRIGGER_CASE",
                            "evals/trigger_cases.yaml",
                            f"Case '{cid}' must have 'prompt' and 'expected'",
                        )
                    )
                    continue
                if exp != "none":
                    if exp not in actual_skills:
                        issues.append(
                            Issue(
                                "error",
                                "UNKNOWN_EVAL_SKILL",
                                "evals/trigger_cases.yaml",
                                f"Case '{cid}' expects unknown skill '{exp}'",
                            )
                        )
                    else:
                        covered.add(exp)
                for a in acc:
                    if a != "none" and a not in actual_skills:
                        issues.append(
                            Issue(
                                "error",
                                "UNKNOWN_EVAL_SKILL",
                                "evals/trigger_cases.yaml",
                                f"Case '{cid}' lists unknown acceptable skill '{a}'",
                            )
                        )
            missing_cov = sorted(actual_skills - covered)
            if missing_cov:
                issues.append(
                    Issue(
                        "warning",
                        "EVAL_TRIGGER_GAP",
                        "evals/trigger_cases.yaml",
                        f"Skills without a primary trigger eval case: {missing_cov}",
                    )
                )

    quality_file = evals_dir / "quality_cases.yaml"
    if quality_file.is_file():
        try:
            data = yaml.safe_load(quality_file.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            issues.append(
                Issue("error", "INVALID_EVAL_YAML", "evals/quality_cases.yaml", str(exc))
            )
            data = None
        if isinstance(data, dict) and isinstance(data.get("cases"), list):
            covered_q: set[str] = set()
            seen_q_ids: set[str] = set()
            for idx, case in enumerate(data["cases"]):
                cid = case.get("id", f"index-{idx}")
                if cid in seen_q_ids:
                    issues.append(
                        Issue(
                            "error",
                            "DUPLICATE_EVAL_ID",
                            "evals/quality_cases.yaml",
                            f"Duplicate quality case id: '{cid}'",
                        )
                    )
                seen_q_ids.add(cid)
                skill = case.get("skill")
                if not skill or skill not in actual_skills:
                    issues.append(
                        Issue(
                            "error",
                            "UNKNOWN_EVAL_SKILL",
                            "evals/quality_cases.yaml",
                            f"Quality case '{cid}' references unknown skill '{skill}'",
                        )
                    )
                    continue
                covered_q.add(skill)
                for ref in case.get("references", []):
                    ref_path = repo_root / "skills" / skill / ref
                    if not ref_path.is_file():
                        issues.append(
                            Issue(
                                "error",
                                "BROKEN_EVAL_REFERENCE",
                                "evals/quality_cases.yaml",
                                f"Quality case '{cid}' references missing file 'skills/{skill}/{ref}'",
                            )
                        )
            missing_q = sorted(actual_skills - covered_q)
            if missing_q:
                issues.append(
                    Issue(
                        "warning",
                        "EVAL_QUALITY_GAP",
                        "evals/quality_cases.yaml",
                        f"Skills without a quality eval case: {missing_q}",
                    )
                )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate all Agent Skills in the wisdom monorepo."
    )
    parser.add_argument(
        "--skill",
        action="append",
        help="Validate only specific skill name(s). Can be repeated.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as errors (non-zero exit code).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON output.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress per-skill summary stats; print only issues and verdict.",
    )
    parser.add_argument("--max-skill-lines", type=int, default=150)
    parser.add_argument("--warn-skill-lines", type=int, default=120)
    parser.add_argument("--max-skill-bytes", type=int, default=16000)
    parser.add_argument("--warn-skill-tokens", type=int, default=1850)
    parser.add_argument("--min-skill-tokens", type=int, default=500)
    parser.add_argument("--max-ref-lines", type=int, default=500)
    parser.add_argument("--warn-ref-lines", type=int, default=300)
    parser.add_argument("--warn-ref-tokens", type=int, default=2000)
    parser.add_argument("--min-ref-tokens", type=int, default=250)
    parser.add_argument("--max-desc-chars", type=int, default=1024)
    parser.add_argument("--warn-desc-chars", type=int, default=360)
    parser.add_argument("--min-desc-chars", type=int, default=50)
    parser.add_argument("--warn-catalog-tokens", type=int, default=3000)
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    skills_dir = repo_root / "skills"
    if not skills_dir.is_dir():
        print(f"Error: skills/ directory not found at {skills_dir}", file=sys.stderr)
        return 2

    all_skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    actual_skills = {p.name for p in all_skill_dirs}

    issues: list[Issue] = []
    descriptions: dict[str, str] = {}
    skill_stats: list[dict[str, Any]] = []

    if args.skill:
        target_dirs = []
        for s in args.skill:
            sd = skills_dir / s
            if not sd.is_dir():
                issues.append(
                    Issue("error", "SKILL_NOT_FOUND", f"skills/{s}", f"Skill '{s}' not found")
                )
            else:
                target_dirs.append(sd)
    else:
        target_dirs = all_skill_dirs

    for sd in target_dirs:
        skill_stats.append(validate_skill(repo_root, sd, args, issues, descriptions))

    if not args.skill:
        catalog_chars = sum(len(d) + len(n) + 4 for d, n in descriptions.items())
        catalog_est_tok = catalog_chars // 4
        if catalog_est_tok > args.warn_catalog_tokens:
            issues.append(
                Issue(
                    "warning",
                    "CATALOG_TOKENS_HIGH",
                    "skills/*/SKILL.md",
                    f"Full skill catalog is ~{catalog_est_tok} est. tokens (SLM catalog budget <= {args.warn_catalog_tokens})",
                )
            )
        validate_shared_sync(repo_root, issues)
        validate_readme(repo_root, actual_skills, issues)
        validate_stray_skills(repo_root, issues)
        validate_evals(repo_root, actual_skills, issues)

    errors = [i for i in issues if i.severity == "error"]
    warnings = [i for i in issues if i.severity == "warning"]
    failed = bool(errors) or (args.strict and bool(warnings))

    if args.json:
        payload = {
            "ok": not failed,
            "strict": args.strict,
            "skills_checked": len(target_dirs),
            "error_count": len(errors),
            "warning_count": len(warnings),
            "issues": [asdict(i) for i in issues],
            "stats": skill_stats,
        }
        print(json.dumps(payload, indent=2))
    else:
        if not args.quiet:
            max_s_lines = max((s["skill_md_lines"] for s in skill_stats), default=0)
            max_s_tok = max((s.get("skill_md_est_tokens", 0) for s in skill_stats), default=0)
            max_r_lines = max((s["max_ref_lines"] for s in skill_stats), default=0)
            max_r_tok = max((s.get("max_ref_est_tokens", 0) for s in skill_stats), default=0)
            max_desc = max((s["description_chars"] for s in skill_stats), default=0)
            cat_tok = sum(len(d) + len(n) + 4 for d, n in descriptions.items()) // 4
            total_refs = sum(s["reference_files"] for s in skill_stats)
            print(
                f"Checked {len(target_dirs)} skill(s) ({total_refs} refs) | "
                f"catalog: ~{cat_tok} tok (max desc {max_desc}c) | "
                f"max SKILL.md: {max_s_lines}L/~{max_s_tok}t | max ref: {max_r_lines}L/~{max_r_tok}t"
            )

        for issue in issues:
            tag = "ERROR" if issue.severity == "error" else "WARN "
            print(f"[{tag}] {issue.code} ({issue.path}): {issue.message}")

        verdict = "FAILED" if failed else "PASSED"
        print(
            f"\n{verdict}: {len(errors)} error(s), {len(warnings)} warning(s)"
            + (" (strict mode)" if args.strict else "")
        )

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
