#!/usr/bin/env bash

count=0

show_count() {
    printf '\033[H\033[2Kcount=%d\n' "$count"
}

show_count
while IFS= read -rs command; do
    case "$command" in
        up)
            if (( count < 2 )); then
                count=$((count + 1))
            fi
            ;;
        down)
            if (( count > 0 )) || [[ ${1:-} == --broken ]]; then
                count=$((count - 1))
            fi
            ;;
    esac
    show_count
done
