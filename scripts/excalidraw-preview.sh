#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  excalidraw-preview.sh [--public] [--desc "text"] <file.excalidraw>

Creates a GitHub gist from a local .excalidraw file and prints:
  - GIST_URL
  - RAW_URL
  - EXCALIDRAW_URL

Requirements:
  - gh installed and authenticated with gist scope
  - python3 available for validation and URL encoding
EOF
}

die() {
  printf '%s\n' "$*" >&2
  exit 1
}

public=false
desc="Excalidraw preview"
file=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --help|-h)
      usage
      exit 0
      ;;
    --public)
      public=true
      shift
      ;;
    --desc)
      [[ $# -ge 2 ]] || die "Missing value for --desc"
      desc="$2"
      shift 2
      ;;
    --*)
      die "Unknown option: $1"
      ;;
    *)
      [[ -z "$file" ]] || die "Only one .excalidraw file can be published at a time"
      file="$1"
      shift
      ;;
  esac
done

[[ -n "$file" ]] || {
  usage >&2
  exit 2
}

[[ -f "$file" ]] || die "File not found: $file"
[[ -s "$file" ]] || die "File is empty: $file"
[[ "$file" == *.excalidraw ]] || die "Expected a .excalidraw file: $file"

command -v gh >/dev/null 2>&1 || die "Missing required binary: gh"
command -v python3 >/dev/null 2>&1 || die "Missing required binary: python3"

gh auth status >/dev/null 2>&1 || die "GitHub CLI is not authenticated. Run: gh auth login"

python3 - "$file" <<'PY' || die "Invalid Excalidraw JSON: $file"
import json
import sys

path = sys.argv[1]
with open(path, "r", encoding="utf-8") as handle:
    data = json.load(handle)

if not isinstance(data, dict):
    raise SystemExit(1)

if data.get("type") != "excalidraw":
    raise SystemExit(1)

if not isinstance(data.get("elements"), list):
    raise SystemExit(1)
PY

args=(gist create "$file" --desc "$desc")
if [[ "$public" == true ]]; then
  args+=(--public)
fi

gist_url="$(gh "${args[@]}")"
[[ -n "$gist_url" ]] || die "Failed to create gist"

gist_id="${gist_url##*/}"
raw_url="$(gh api "gists/$gist_id" --jq '.files | to_entries[0].value.raw_url')"
[[ -n "$raw_url" && "$raw_url" != "null" ]] || die "Failed to resolve gist raw_url"

python3 - "$raw_url" <<'PY' || die "Resolved raw_url is not reachable: $raw_url"
import sys
import urllib.request

raw = sys.argv[1]
request = urllib.request.Request(raw, method="HEAD")
with urllib.request.urlopen(request, timeout=20) as response:
    if response.status < 200 or response.status >= 400:
        raise SystemExit(1)
PY

excalidraw_url="$(python3 - "$raw_url" <<'PY'
import sys
import urllib.parse

raw = sys.argv[1]
print("https://excalidraw.com/#url=" + urllib.parse.quote(raw, safe=""))
PY
)"

printf 'GIST_URL=%s\n' "$gist_url"
printf 'RAW_URL=%s\n' "$raw_url"
printf 'EXCALIDRAW_URL=%s\n' "$excalidraw_url"
