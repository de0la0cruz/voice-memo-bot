#!/bin/sh
# Regenerate SHA256SUMS (all tracked files except SHA256SUMS itself). Works on macOS and Linux.
cd "$(dirname "$0")/.." || exit 1
if command -v sha256sum >/dev/null; then H="sha256sum"; else H="shasum -a 256"; fi
find . -type f ! -path './.git/*' ! -name SHA256SUMS ! -name .DS_Store ! -path '*/__pycache__/*' ! -name '*.pyc' | sed 's|^\./||' | LC_ALL=C sort | while read -r f; do $H "$f"; done > SHA256SUMS
