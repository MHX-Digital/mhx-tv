#!/usr/bin/env bash
# Runs the web checks on a clean LF clone of HEAD and records the result as a commit status on GitHub. Used while
# GitHub-hosted runners are unavailable to the organization. Needs git, Python 3, Node and the GitHub CLI.
set -uo pipefail
repo=MHX-Digital/mhx-tv
root="$(git rev-parse --show-toplevel)"
sha="$(git -C "$root" rev-parse HEAD)"
tmp="$(mktemp -d)"
git -c core.autocrlf=false -c core.eol=lf clone -q "$root" "$tmp/src"
git -C "$tmp/src" -c core.autocrlf=false checkout -q "$sha"
if (cd "$tmp/src" && bash tools/check.sh web); then state=success; text="passed"; else state=failure; text="failed"; fi
rm -rf "$tmp"
gh api "repos/$repo/statuses/$sha" -f state="$state" -f context="local/web-check" \
  -f description="tools/check.sh web $text on a maintainer machine (hosted runners unavailable)" >/dev/null
echo "local/web-check: $state ($sha)"
[ "$state" = success ]
