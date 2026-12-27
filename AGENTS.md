# AGENTS.md — Distribution Repository Notice

This repository (`wisdom`) is a **public distribution artifact** (the compiled output) for Agent Skills, Claude Code marketplace (`.claude-plugin/marketplace.json`), and Antigravity plugin (`plugin.json`).

- **Do not edit build tooling, evals, or shared references here.**
- All human-authored knowledge (`src/knowledge/`), source assets (`src/assets/`), build/validation scripts (`build/`), shared domain references (`build/shared/`), and evaluation suites (`tests/`) live in the sibling private repository `../wisdom-src`.
- Make changes from `../wisdom-src`, run its validation and packaging pipeline against `../wisdom`, and tag releases (`vX.Y.Z`) here so `.github/workflows/release.yml` publishes the GitHub Release.
