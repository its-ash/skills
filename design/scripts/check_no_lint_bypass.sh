#!/usr/bin/env bash
set -euo pipefail

usage() { echo "usage: $(basename "$0") [--staged] [base-ref]" >&2; exit 2; }

staged=0 base=""
for arg in "$@"; do
  case "$arg" in
    --staged) staged=1 ;;
    -h|--help) usage ;;
    -*) usage ;;
    *) [[ -z "$base" ]] && base="$arg" || usage ;;
  esac
done

git rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "error: not a git repository" >&2; exit 2; }

if [[ -n "$base" ]]; then
  git rev-parse -q --verify "${base}^{commit}" >/dev/null || { echo "error: unknown ref '$base'" >&2; exit 2; }
else
  for ref in origin/main origin/master main master; do
    if git rev-parse -q --verify "${ref}^{commit}" >/dev/null; then
      base=$(git merge-base HEAD "$ref" 2>/dev/null || true)
      if [[ -n "$base" ]]; then break; fi
    fi
  done
  [[ -n "$base" ]] || base=$(git rev-parse -q --verify HEAD || git hash-object -t tree /dev/null)
fi

pattern='(eslint-disable|stylelint-disable|@ts-ignore|@ts-nocheck|@ts-expect-error|biome-ignore|oxlint-disable|swiftlint:disable|ktlint-disable|@Suppress(Warnings)?[(]|//[[:space:]]*ignore(_for_file)?:|NOLINT|#[[:space:]]*noqa|#[[:space:]]*type:[[:space:]]*ignore)'

if (( staged )); then
  diff_out=$(git diff --cached --no-color --unified=0 --no-ext-diff "$base" --)
else
  diff_out=$(git diff --no-color --unified=0 --no-ext-diff "$base" --)
fi

hits=$(printf '%s\n' "$diff_out" | awk -v re="$pattern" '
  /^\+\+\+ / { f = ($2 == "/dev/null") ? "" : substr($0, 7); next }
  /^@@/ { if (match($0, /\+[0-9]+/)) ln = substr($0, RSTART + 1, RLENGTH - 1) + 0; next }
  /^\+/ { if (f != "" && $0 ~ re) print f ":" ln ":" substr($0, 2); ln++; next }
')

if (( ! staged )); then
  while IFS= read -r -d '' file; do
    if [[ ! -f "$file" ]] || ! grep -Iq . "$file" 2>/dev/null; then continue; fi
    found=$(grep -nE "$pattern" "$file" 2>/dev/null | sed "s|^|$file:|" || true)
    if [[ -n "$found" ]]; then hits+=$'\n'"$found"; fi
  done < <(git ls-files --others --exclude-standard -z)
fi

hits=$(printf '%s\n' "$hits" | sed '/^$/d')
if [[ -n "$hits" ]]; then
  count=$(printf '%s\n' "$hits" | wc -l | tr -d ' ')
  echo "FAIL: $count new lint-bypass directive(s) vs $base" >&2
  printf '%s\n' "$hits" >&2
  exit 1
fi
echo "PASS: 0 new lint-bypass directives vs $base"
