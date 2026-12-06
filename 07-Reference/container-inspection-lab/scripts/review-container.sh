#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo 'Usage: bash review-container.sh CONTAINER' >&2
  exit 2
fi

command -v docker >/dev/null 2>&1 || {
  echo 'Docker CLI is required' >&2
  exit 127
}
command -v python3 >/dev/null 2>&1 || {
  echo 'Python 3 is required' >&2
  exit 127
}

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Raw inspect output may contain secrets; stream without logging or saving.
docker inspect --type container "$1" | python3 "$script_dir/summarize-inspect.py" -
