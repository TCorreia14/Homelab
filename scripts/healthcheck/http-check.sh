#!/usr/bin/env bash
# Minimal HTTP(S) availability check. Requires curl.
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 https://service.example.invalid/health" >&2
  exit 2
fi

url="$1"
if [[ ! "$url" =~ ^https?:// ]]; then
  echo "ERROR: URL must start with http:// or https://" >&2
  exit 2
fi

if ! command -v curl >/dev/null 2>&1; then
  echo "ERROR: curl is required" >&2
  exit 2
fi

if curl --fail --silent --show-error --location --max-time 10 "$url" >/dev/null; then
  echo "OK: endpoint responded successfully"
else
  echo "ERROR: endpoint check failed" >&2
  exit 1
fi
