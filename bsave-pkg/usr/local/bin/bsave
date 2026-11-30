#!/bin/bash
set -euo pipefail

cmd="${1:-}"
path="${2:-}"

case "$cmd" in
  save)
    if [[ -z "$path" ]]; then
      exit 1
    fi
    if [[ ! -e "$path" ]]; then
      echo "No such file in directory: $path" >&2
      exit 1
    fi
    sudo chattr +i "$path"
    lsattr "$path"
    ;;
  unsave)
    if [[ -z "$path" ]]; then
      exit 1
    fi
    if [[ ! -e "$path" ]]; then
      echo "No such file in directory: $path" >&2
      exit 1
    fi
    sudo chattr -i "$path"
    lsattr "$path"
    ;;
  "")
    echo "Using: $(basename "$0") {update|select <path>}" >&2
    exit 1
    ;;
  *)
    echo "Not found command: $cmd" >&2
    exit 1
    ;;
esac

