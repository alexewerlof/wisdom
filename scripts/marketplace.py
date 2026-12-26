#!/usr/bin/env python3
"""Generate / check Claude Code and Antigravity plugin manifests from skills/ + DOMAIN_SKILLS.

Generates and schema-validates:
  - .claude-plugin/marketplace.json  (one Claude Code plugin per pillar)
  - plugin.json                      (single Antigravity plugin bundling skills/)

Skills stay in place under skills/ (no moves). `metadata.version` in
.claude-plugin/marketplace.json is the single source of truth for the repo's
semantic version, mirrored into plugin.json `version`, and must match the git
release tag `v<version>` (see scripts/validate-version.py).

Usage:
  ./scripts/marketplace.py                  # rewrite manifests (keeps version)
  ./scripts/marketplace.py --version 1.2.0  # rewrite manifests and set version
  ./scripts/marketplace.py --check          # exit 1 if any manifest is stale

Outputs are validated against their vendored official JSON schemas in
scripts/schemas/ before being written or accepted.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE_OUT = ROOT / ".claude-plugin" / "marketplace.json"
CLAUDE_SCHEMA_URL = "https://json.schemastore.org/claude-code-marketplace.json"
# Vendored copy of the SchemaStore schema (refresh: curl -fsSL $CLAUDE_SCHEMA_URL -o <this file>)
CLAUDE_SCHEMA_FILE = ROOT / "scripts" / "schemas" / "claude-code-marketplace.schema.json"

AGY_OUT = ROOT / "plugin.json"
AGY_SCHEMA_URL = "https://antigravity.google/schemas/v1/plugin.json"
# Vendored copy of the Antigravity schema (refresh: curl -fsSL $AGY_SCHEMA_URL -o <this file>)
AGY_SCHEMA_FILE = ROOT / "scripts" / "schemas" / "antigravity-plugin.schema.json"
AGY_LOGO = "assets/logo.png"

PILLARS = {
    "work-in-writing": "Decision records, RFCs, PRDs, PRRs, POCs, six-pagers, TDD, tech radar and voice skills for engineering writing.",
    "reliability-engineering": "SLI/SLO/error budget modeling, SRE practices and resilient architecture patterns.",
    "tech-leadership": "Staff+ role design, onboarding, influence, taskforces and async communication.",
    "tech-strategy": "Tech strategy, landscape mapping, tech investment/debt and anti-cargo-cult transformation.",
    "org-architecture": "Ownership audits, org topology design and platform strategy.",
    "ai-engineering": "AI systems architecture, security, multi-agent reliability, adoption, SLM harnesses and local runtimes.",
    "job-hunting": "Career profile building, ATS-safe CV tailoring, interview preparation and jurisdiction-aware candidate data erasure.",
}


def domain_skills() -> dict[str, list[str]]:
    text = (ROOT / "scripts" / "sync-shared.sh").read_text(encoding="utf-8")
    return {m[0]: m[1].split() for m in re.findall(r'\["([^"]+)"\]="([^"]+)"', text)}


def current_version() -> str:
    if CLAUDE_OUT.exists():
        return json.loads(CLAUDE_OUT.read_text(encoding="utf-8"))["metadata"]["version"]
    return "1.0.0"


def build_claude(version: str, domains: dict[str, list[str]]) -> dict:
    plugins = []
    for domain, skills in sorted(domains.items()):
        plugins.append({
            "name": domain,
            "description": PILLARS.get(domain, domain),
            "version": version,
            "source": "./",
            "strict": False,
            "skills": [f"./skills/{s}" for s in sorted(skills)],
        })
    return {
        "$schema": CLAUDE_SCHEMA_URL,
        "name": "wisdom",
        "owner": {"name": "Alex Ewerlöf"},
        "metadata": {
            "description": f"Battle-tested software engineering skills across {len(plugins)} pillars.",
            "version": version,
        },
        "plugins": plugins,
    }


def build_antigravity(version: str, domains: dict[str, list[str]]) -> dict:
    return {
        "$schema": AGY_SCHEMA_URL,
        "name": "wisdom",
        "displayName": "Wisdom",
        "version": version,
        "description": (
            f"Battle-tested software engineering skills across {len(domains)} pillars: "
            "written collaboration, SRE/SLOs, Staff+ leadership, tech strategy, "
            "org architecture, AI systems, and job hunting."
        ),
        "logo": AGY_LOGO,
        "suggestedPrompts": [
            "Draft a Technical Design Document (TDD) and audit its failure modes",
            "Model SLIs, SLOs, and multi-window burn-rate alerts for my service",
            "Audit our team ownership and platform boundaries for bottlenecks",
        ],
        "author": {
            "name": "Alex Ewerlöf",
            "url": "https://alexewerlof.com",
        },
        "homepage": "https://github.com/alexewerlof/wisdom#readme",
        "repository": "https://github.com/alexewerlof/wisdom",
        "license": "Apache-2.0",
        "keywords": [
            "software-engineering",
            "sre",
            "slo",
            "architecture",
            "staff-engineering",
            "tech-strategy",
            "org-architecture",
            "ai-engineering",
            "adr",
            "tdd",
            "prr",
        ],
    }


def validate_doc(doc: dict, schema_file: Path, validator_cls, label: str) -> bool:
    schema = json.loads(schema_file.read_text(encoding="utf-8"))
    errors = list(validator_cls(schema).iter_errors(doc))
    for e in errors:
        path = "/".join(map(str, e.path)) or "<root>"
        print(f"SCHEMA ERROR ({label}) at {path}: {e.message[:200]}", file=sys.stderr)
    return not errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--version")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.version and not re.fullmatch(r"\d+\.\d+\.\d+", a.version):
        print("Error: --version must be MAJOR.MINOR.PATCH", file=sys.stderr)
        return 2
    try:
        version = a.version or current_version()
    except (OSError, KeyError, ValueError):
        print("Error: existing marketplace.json unreadable; pass --version", file=sys.stderr)
        return 2

    try:
        import jsonschema
    except ImportError:
        print("Error: jsonschema required (python3 -m pip install jsonschema pyyaml).", file=sys.stderr)
        return 2

    if not (ROOT / AGY_LOGO).is_file():
        print(f"Error: Antigravity plugin logo missing at {AGY_LOGO}", file=sys.stderr)
        return 1

    domains = domain_skills()
    targets = [
        (CLAUDE_OUT, build_claude(version, domains), CLAUDE_SCHEMA_FILE, jsonschema.Draft7Validator),
        (AGY_OUT, build_antigravity(version, domains), AGY_SCHEMA_FILE, jsonschema.Draft202012Validator),
    ]

    ok = True
    rendered: list[tuple[Path, str]] = []
    for out_path, doc, schema_file, validator_cls in targets:
        rel = out_path.relative_to(ROOT).as_posix()
        if not validate_doc(doc, schema_file, validator_cls, rel):
            ok = False
        rendered.append((out_path, json.dumps(doc, indent=2, ensure_ascii=False) + "\n"))
    if not ok:
        return 1

    if a.check:
        stale = False
        for out_path, new in rendered:
            rel = out_path.relative_to(ROOT).as_posix()
            if not out_path.exists() or out_path.read_text(encoding="utf-8") != new:
                print(f"STALE: {rel} - run ./scripts/marketplace.py")
                stale = True
        if stale:
            return 1
        print("Plugin manifests (.claude-plugin/marketplace.json, plugin.json) are up to date")
        return 0

    for out_path, new in rendered:
        out_path.parent.mkdir(exist_ok=True)
        out_path.write_text(new, encoding="utf-8")
        print(f"Wrote {out_path.relative_to(ROOT)} (version {version})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
