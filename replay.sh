#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp *.py companion.tex "$work/"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
for item in count:counts check:checks direct:direct representatives:catalogues; do
    python3 "$work/${item%:*}.py" > "$work/${item#*:}.log"
    diff -u "${item#*:}.log" "$work/${item#*:}.log"
done
for file in degree-12.csv degree-16.csv; do cmp "$file" "$work/$file"; done
echo "All four logs and both catalogues agree."
