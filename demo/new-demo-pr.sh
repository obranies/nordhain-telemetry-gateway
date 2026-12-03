#!/usr/bin/env bash
# Creates a fresh demo pull request from the fixed starting point (tag demo-start).
# Run from the repository root: ./demo/new-demo-pr.sh
set -euo pipefail

BRANCH="feature/device-search-$(date +%m%d-%H%M%S)"

git fetch --quiet origin --tags
git switch --quiet -c "$BRANCH" demo-start
git am --quiet demo/feature-device-search.patch
git push --quiet -u origin "$BRANCH"
gh pr create --base main --head "$BRANCH" \
  --title "Add device search by product line" \
  --body "Adds a lookup so Product Security can find all devices of a product line when a vulnerability is reported (CRA impact analysis)."
git switch --quiet main
echo "Demo PR created from branch $BRANCH"
