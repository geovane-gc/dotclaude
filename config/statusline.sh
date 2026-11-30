#!/usr/bin/env bash
# Claude Code status line: branch | modelo | contexto
in=$(cat)
j() { printf '%s' "$in" | jq -r "$1 // empty" 2>/dev/null; }

DIM=$'\033[2m'; RESET=$'\033[0m'
CYAN=$'\033[36m'; MAGENTA=$'\033[35m'
GREEN=$'\033[32m'; YELLOW=$'\033[33m'; RED=$'\033[31m'

dir=$(j '.workspace.current_dir')
model=$(j '.model.display_name')

# branch: worktree do payload, senao pergunta ao git
branch=$(j '.worktree.branch')
[ -z "$branch" ] && branch=$(git -C "${dir:-.}" branch --show-current 2>/dev/null)
[ -z "$branch" ] && branch=$(git -C "${dir:-.}" rev-parse --short HEAD 2>/dev/null)

used=$(j '.context_window.total_input_tokens')
size=$(j '.context_window.context_window_size')
pct=$(j '.context_window.used_percentage')

# uso do plano (Pro/Max, aparece apos a 1a resposta da API)
r5p=$(j '.rate_limits.five_hour.used_percentage')
r5r=$(j '.rate_limits.five_hour.resets_at')
r7p=$(j '.rate_limits.seven_day.used_percentage')

fmt_eta() {  # segundos-epoch -> "2h14m" ou "43m"
  local now diff h m
  now=$(date +%s); diff=$(( ${1:-0} - now ))
  [ "$diff" -lt 0 ] && diff=0
  h=$(( diff / 3600 )); m=$(( (diff % 3600) / 60 ))
  if [ "$h" -gt 0 ]; then printf '%dh%02dm' "$h" "$m"; else printf '%dm' "$m"; fi
}

out=""
[ -n "$branch" ] && out+="${CYAN}⎇ ${branch}${RESET}"
if [ -n "$model" ]; then
  [ -n "$out" ] && out+="${DIM} · ${RESET}"
  out+="${MAGENTA}${model}${RESET}"
fi

if [ -n "$pct" ] && [ -n "$size" ]; then
  p=$(printf '%.0f' "$pct")
  if   [ "$p" -ge 80 ]; then c=$RED
  elif [ "$p" -ge 50 ]; then c=$YELLOW
  else c=$GREEN; fi
  filled=$(( p / 10 )); [ "$filled" -gt 10 ] && filled=10
  bar=""
  for ((i=0;i<10;i++)); do [ "$i" -lt "$filled" ] && bar+="█" || bar+="░"; done
  uk=$(( ${used:-0} / 1000 )); sk=$(( size / 1000 ))
  if [ "$sk" -ge 1000 ]; then sz=$(awk "BEGIN{printf \"%.1fM\", $sk/1000}"); else sz="${sk}k"; fi
  [ -n "$out" ] && out+="${DIM} · ${RESET}"
  out+="${c}${bar} ${p}%${RESET}${DIM} ctx ${uk}k/${sz}${RESET}"
fi

if [ -n "$r5p" ]; then
  p5=$(printf '%.0f' "$r5p")
  if   [ "$p5" -ge 80 ]; then cu=$RED
  elif [ "$p5" -ge 50 ]; then cu=$YELLOW
  else cu=$GREEN; fi
  [ -n "$out" ] && out+="${DIM} · ${RESET}"
  out+="${cu}5h ${p5}%${RESET}"
  [ -n "$r5r" ] && out+="${DIM} ↻ $(fmt_eta "$r5r")${RESET}"
  if [ -n "$r7p" ]; then
    p7=$(printf '%.0f' "$r7p")
    out+="${DIM} · 7d ${p7}%${RESET}"
  fi
fi

printf '%s' "$out"
