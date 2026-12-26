#!/usr/bin/env python3
"""Enforce semantic versioning against git release tags (`vMAJOR.MINOR.PATCH`).

Rules (version = .claude-plugin/marketplace.json metadata.version):
  1. Version is valid semver and every plugin entry (plus root plugin.json) carries the same version.
  2. If HEAD carries a v* tag, it must equal v<version>.
  3. If skills/, _shared/, .claude-plugin/, or plugin.json changed since the latest tag
     the version must be strictly greater than that tag:
       - a skill was added      -> at least a MINOR bump
       - a skill was removed    -> MAJOR bump
       - any other change       -> at least a PATCH bump
  4. If nothing changed, version must equal the latest tag.
No tags yet -> passes with a reminder to tag the first release.

Usage: ./scripts/validate-version.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
WATCHED = ["skills", "_shared", ".claude-plugin", "plugin.json"]


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()


def parse(v: str) -> tuple[int, int, int]:
    return tuple(int(x) for x in SEMVER.match(v).groups())  # type: ignore[return-value]


def fail(msg: str) -> int:
    print(f"VERSION ERROR: {msg}", file=sys.stderr)
    return 1


def main() -> int:
    path = ROOT / ".claude-plugin" / "marketplace.json"
    if not path.exists():
        return fail("missing .claude-plugin/marketplace.json (run scripts/marketplace.py)")
    data = json.loads(path.read_text(encoding="utf-8"))
    version = data.get("metadata", {}).get("version", "")
    if not SEMVER.match(version):
        return fail(f"metadata.version {version!r} is not MAJOR.MINOR.PATCH")
    for p in data.get("plugins", []):
        if p.get("version") != version:
            return fail(f"plugin {p.get('name')} version {p.get('version')} != {version}")

    agy_path = ROOT / "plugin.json"
    if not agy_path.exists():
        return fail("missing plugin.json (run scripts/marketplace.py)")
    agy_version = json.loads(agy_path.read_text(encoding="utf-8")).get("version", "")
    if agy_version != version:
        return fail(f"plugin.json version {agy_version!r} != {version}")

    tags = [t for t in git("tag", "--list", "v*").splitlines() if SEMVER.match(t[1:])]
    if not tags:
        print(f"No release tags yet. Current version {version}; tag first release: git tag v{version}")
        return 0
    latest = max(tags, key=lambda t: parse(t[1:]))
    latest_v = latest[1:]

    head_tags = git("tag", "--points-at", "HEAD").splitlines()
    head_rel = [t for t in head_tags if t in tags]
    if head_rel and f"v{version}" not in head_rel:
        return fail(f"HEAD is tagged {head_rel} but marketplace version is {version}")

    names = git("diff", "--name-status", "--no-renames", latest, "--", *WATCHED).splitlines()
    # include uncommitted/untracked state implicitly via working tree diff above
    changed = bool(names)
    added = removed = False
    for line in names:
        status, _, f = line.partition("\t")
        if re.fullmatch(r"skills/[^/]+/SKILL\.md", f):
            added |= status == "A"
            removed |= status == "D"

    cur, old = parse(version), parse(latest_v)
    if not changed:
        if cur != old:
            return fail(f"no changes since {latest} but version is {version}")
        print(f"OK: version {version} == {latest}, no changes since release")
        return 0
    need = "major" if removed else "minor" if added else "patch"
    floor = {"major": (old[0] + 1, 0, 0), "minor": (old[0], old[1] + 1, 0),
             "patch": (old[0], old[1], old[2] + 1)}[need]
    if cur < floor:
        return fail(f"changes since {latest} require at least a {need} bump "
                    f"(>= {'.'.join(map(str, floor))}), found {version}. "
                    f"Run ./scripts/marketplace.py --version <new>")
    print(f"OK: version {version} > {latest} ({need} bump satisfied). After merge: git tag v{version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
