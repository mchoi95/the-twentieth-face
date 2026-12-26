#!/usr/bin/env bash
# Builds the game and puts it on the gh-pages branch, which GitHub Pages serves.
set -euo pipefail
cd "$(dirname "$0")/.."; node tools/build.mjs; touch dist/.nojekyll
t=$(mktemp -d); cp -r dist/. "$t"; url=$(git remote get-url origin); name=$(git config user.name); mail=$(git config user.email)
cd "$t"; git init -q -b gh-pages; git config user.name "$name"; git config user.email "$mail"; git add -A; git commit -q -m "${1:-Publish the game}"
git push -f "$url" gh-pages; rm -rf "$t"
