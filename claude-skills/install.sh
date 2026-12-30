#!/usr/bin/env bash
# Symlink each skill directory (<skill>/SKILL.md) into Claude Code's skills
# directory and each agent definition (agents/<name>.md) into its agents
# directory. Edits are live immediately; re-run only when a skill or agent is
# added, removed or renamed. New agents are picked up on the next restart.
#
# Usage:
#   ./install.sh                  # link into ~/.claude/{skills,agents}
#   ./install.sh --project        # link into the current git repo's .claude/
#   ./install.sh uninstall [--project]
set -euo pipefail
shopt -s nullglob

repo="$(cd "$(dirname "$0")" && pwd -P)"

action=install
if [[ "${1:-}" == "uninstall" ]]; then
  action=uninstall
  shift
fi

case "${1:-}" in
  "") base="$HOME/.claude" ;;
  --project)
    root="$(git rev-parse --show-toplevel 2>/dev/null)" || {
      echo "--project must be run inside a git repo" >&2; exit 1; }
    base="$root/.claude" ;;
  *) echo "Usage: $0 [uninstall] [--project]" >&2; exit 1 ;;
esac

# sync_links <target dir> <source>...  — link each source into the target
# (install), or remove every link in the target that points into this repo
# (uninstall, which also clears links for sources that have since gone).
sync_links() {
  local target="$1"; shift
  local count=0 link src
  if [[ "$action" == install ]]; then
    mkdir -p "$target"
    # Prune dangling links into this repo (e.g. skills renamed or removed).
    for link in "$target"/*; do
      if [[ -L "$link" && ! -e "$link" && "$(readlink "$link")" == "$repo"/* ]]; then
        rm "$link"
      fi
    done
    for src in "$@"; do
      link="$target/$(basename "$src")"
      if [[ -e "$link" && ! -L "$link" ]]; then
        echo "skip: $link exists and is not a symlink" >&2
        continue
      fi
      ln -snf "$src" "$link"
      count=$((count + 1))
    done
  else
    for link in "$target"/*; do
      if [[ -L "$link" && "$(readlink "$link")" == "$repo"/* ]]; then
        rm "$link"
        count=$((count + 1))
      fi
    done
  fi
  echo "${action} done: $count in $target"
}

skills=()
for skill_md in "$repo"/*/SKILL.md; do
  skills+=("$(dirname "$skill_md")")
done

sync_links "$base/skills" ${skills[@]+"${skills[@]}"}
sync_links "$base/agents" "$repo"/agents/*.md
