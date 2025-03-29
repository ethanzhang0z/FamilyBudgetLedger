#!/usr/bin/env bash
set -euo pipefail

root_dir="$(cd "$(dirname "$0")/.." && pwd)"
ledger_file="${1:-$root_dir/ledger.fbl}"

touch "$ledger_file"
echo "Ledger at: $ledger_file"

