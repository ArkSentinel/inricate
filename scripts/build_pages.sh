#!/bin/sh
# Cloudflare Pages build entrypoint.
#
# Regenerates the HTML pages and stages only the published static site in
# dist/ so Cloudflare never uploads repo sources, caches, or the uninstalled
# starlight node_modules symlink (which breaks asset validation).
set -eu
cd "$(dirname "$0")/.."

python3 scripts/build.py

rm -rf dist
mkdir -p dist

for item in * .[!.]*; do
    [ -e "$item" ] || [ -L "$item" ] || continue
    case "$item" in
        .git|.github|.gitignore|.npm-cache|.pw-audit|.tmp-capture|\
        dist|content|scripts|starlight-docs|starlight-cad-docs|\
        README.md|AGENTS.md|DESIGN.md)
            continue
            ;;
    esac
    cp -R "$item" dist/
done

echo "Staged $(find dist -type f | wc -l | tr -d ' ') files in dist/"
