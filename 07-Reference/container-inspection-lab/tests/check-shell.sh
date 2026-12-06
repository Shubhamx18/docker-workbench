#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
bash -n "$root/scripts/review-container.sh"
bash -n "$root/tests/check-shell.sh"
echo 'Shell syntax validation passed'
