#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PORT="${1:-8765}"

if ! [[ "$PORT" =~ ^[0-9]+$ ]]; then
  echo "用法: $0 [port]" >&2
  exit 1
fi

exec python3 "$DIR/server.py" "$PORT"
