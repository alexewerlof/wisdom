#!/usr/bin/env bash
# Syncs canonical domain-scoped shared reference files from _shared/<domain>/
# into each skill's references/ directory.
#
# Using copies instead of symlinks guarantees 100% portability across Windows,
# macOS, Linux, and single-skill installs via:
#   npx skills add alexewerlof/wisdom --skill <name>
#
# Usage:
#   ./scripts/sync-shared.sh          # Copy shared docs into all registered skills
#   ./scripts/sync-shared.sh --check  # Verify all skills are registered and in sync (exit 1 on drift)

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SHARED_DIR="$REPO_ROOT/_shared"
SKILLS_DIR="$REPO_ROOT/skills"
CHECK_ONLY=false

if [[ "${1:-}" == "--check" ]]; then
  CHECK_ONLY=true
fi

if [[ ! -d "$SHARED_DIR" ]]; then
  echo "Error: Shared directory not found at $SHARED_DIR" >&2
  exit 1
fi

# Domain -> space-separated skill names
declare -A DOMAIN_SKILLS=(
  ["work-in-writing"]="decision-record poc tdd prd six-pager prr tech-radar rfc alex-voice"
  ["reliability-engineering"]="service-level-modeling slo-error-budgets sre-practices resilient-architecture-patterns"
  ["tech-leadership"]="staff-plus-role-design staff-onboarding reaching-clarity-and-influence ephemeral-taskforce focus-and-async-communication"
  ["tech-strategy"]="tech-strategy landscape-mapping tech-investment-and-debt anti-cargo-cult-transformation"
  ["org-architecture"]="ownership-audit org-topology-design platform-strategy"
  ["ai-engineering"]="ai-systems-architecture ai-security-and-firewall multi-agent-reliability ai-fluency-and-adoption slm-harness local-runtimes"
  ["job-hunting"]="candidate-profiler cv-tailor interview-prep candidate-data-erasure"
)

drift_found=0
declare -A SEEN_SKILLS=()

for domain in "${!DOMAIN_SKILLS[@]}"; do
  domain_shared_dir="$SHARED_DIR/$domain"
  if [[ ! -d "$domain_shared_dir" ]]; then
    echo "Error: Domain shared directory not found at $domain_shared_dir" >&2
    exit 1
  fi

  for skill_name in ${DOMAIN_SKILLS[$domain]}; do
    SEEN_SKILLS["$skill_name"]=1
    skill_dir="$SKILLS_DIR/$skill_name"
    if [[ ! -d "$skill_dir" ]]; then
      echo "Error: Registered skill directory not found: skills/$skill_name" >&2
      drift_found=1
      continue
    fi

    ref_dir="$skill_dir/references"
    mkdir -p "$ref_dir"

    for src_file in "$domain_shared_dir"/*.md "$domain_shared_dir"/*.json; do
      [[ -f "$src_file" ]] || continue
      filename="$(basename "$src_file")"
      dest_file="$ref_dir/$filename"

      if [[ "$CHECK_ONLY" == true ]]; then
        if [[ ! -f "$dest_file" ]] || ! cmp -s "$src_file" "$dest_file"; then
          echo "DRIFT: skills/$skill_name/references/$filename differs from _shared/$domain/$filename"
          drift_found=1
        fi
      else
        cp "$src_file" "$dest_file"
        echo "Synced: _shared/$domain/$filename -> skills/$skill_name/references/$filename"
      fi
    done
  done
done

# Ensure no skill directory under skills/ was forgotten from DOMAIN_SKILLS
for skill_dir in "$SKILLS_DIR"/*/; do
  [[ -d "$skill_dir" ]] || continue
  skill_name="$(basename "$skill_dir")"
  if [[ -z "${SEEN_SKILLS[$skill_name]:-}" ]]; then
    echo "UNREGISTERED: skills/$skill_name is not mapped to a domain in scripts/sync-shared.sh" >&2
    drift_found=1
  fi
done

if [[ "$CHECK_ONLY" == true ]]; then
  if [[ "$drift_found" -ne 0 ]]; then
    echo "Shared references check failed. Run ./scripts/sync-shared.sh or update DOMAIN_SKILLS." >&2
    exit 1
  fi
  echo "OK: All skill shared references are registered and in sync."
fi
