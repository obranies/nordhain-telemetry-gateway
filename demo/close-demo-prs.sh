#!/usr/bin/env bash
# Closes all open demo pull requests and deletes their branches, so rehearsals start clean.
set -euo pipefail

for pr in $(gh pr list --state open --search "head:feature/device-search" --json number --jq '.[].number'); do
  gh pr close "$pr" --delete-branch
done
