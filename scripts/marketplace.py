#!/usr/bin/env python3
"""Generate / check .claude-plugin/marketplace.json from skills/ + DOMAIN_SKILLS.

One Claude Code plugin per pillar; skills stay in place under skills/ (no moves).
`metadata.version` is the single source of truth for the repo's semantic version
and must match the git release tag `v<version>` (see scripts/validate-version.py).

Usage:
  ./scripts/marketplace.py                  # rewrite marketplace.json (keeps version)
  ./scripts/marketplace.py --version 1.2.0  # rewrite and set version
  ./scripts/marketplace.py --check          # exit 1 if file is stale

The output is validated against the official SchemaStore schema for Claude Code
marketplaces (vendored in scripts/schemas/) before it is written or accepted.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".claude-plugin" / "marketplace.json"
SCHEMA_URL = "https://json.schemastore.org/claude-code-marketplace.json"
# Vendored copy of the SchemaStore schema (refresh: curl -fsSL $SCHEMA_URL -o <this file>)
SCHEMA_FILE = ROOT / "scripts" / "schemas" / "claude-code-marketplace.schema.json"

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
    if OUT.exists():
        return json.loads(OUT.read_text())["metadata"]["version"]
    return "1.0.0"


def build(version: str) -> dict:
    plugins = []
    for domain, skills in sorted(domain_skills().items()):
        plugins.append({
            "name": domain,
            "description": PILLARS.get(domain, domain),
            "version": version,
            "source": "./",
            "strict": False,
            "skills": [f"./skills/{s}" for s in sorted(skills)],
        })
    return {
        "$schema": SCHEMA_URL,
        "name": "wisdom",
        "owner": {"name": "Alex Ewerlöf"},
        "metadata": {
            "description": f"Battle-tested software engineering skills across {len(plugins)} pillars.",
            "version": version,
        },
        "plugins": plugins,
    }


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
    doc = build(version)
    try:
        import jsonschema
    except ImportError:
        print("Error: jsonschema required (python3 -m pip install jsonschema pyyaml).", file=sys.stderr)
        return 2
    schema = json.loads(SCHEMA_FILE.read_text(encoding="utf-8"))
    errors = list(jsonschema.Draft7Validator(schema).iter_errors(doc))
    for e in errors:
        print(f"SCHEMA ERROR at {'/'.join(map(str, e.path))}: {e.message[:200]}", file=sys.stderr)
    if errors:
        return 1
    new = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
    if a.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != new:
            print("STALE: .claude-plugin/marketplace.json - run ./scripts/marketplace.py")
            return 1
        print("marketplace.json is up to date")
        return 0
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(new, encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} (version {version})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
