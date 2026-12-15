#!/usr/bin/env bash
# Creates a fresh demo pull request from the fixed starting point (tag demo-start).
# Run from the repository root: ./demo/new-demo-pr.sh
set -euo pipefail

main() {
  local branch patch
  branch="feature/device-search-$(date +%m%d-%H%M%S)"
  patch="$(mktemp)"
  git fetch --quiet origin --tags
  git show origin/main:demo/feature-device-search.patch > "$patch"
  git switch --quiet -c "$branch" demo-start
  git am --quiet "$patch"
  rm -f "$patch"
  git push --quiet -u origin "$branch"
  gh pr create --base main --head "$branch" \
    --title "Add device search by product line" \
    --body "Adds a lookup so Product Security can find all devices of a product line when a vulnerability is reported (CRA impact analysis)."
  git switch --quiet main
  echo "Demo PR created from branch $branch"
}

main "$@"
