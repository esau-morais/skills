#!/usr/bin/env bash
# Pull this repo, cloned at ~/.agents, and link its skills into ~/.claude/skills.
# Skills of your own are left alone.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
claude="$HOME/.claude/skills"

git -C "$repo" pull --ff-only origin main
mkdir -p "$claude"

for path in "$claude"/*; do
    [ -L "$path" ] && [ ! -e "$path" ] || continue
    name="$(basename "$path")"
    if [ "$(readlink "$path")" = "../../.agents/skills/$name" ] &&
        [ -n "$(git -C "$repo" log -1 --format=%h -- "skills/$name")" ]; then
        rm "$path"
        echo "removed $name"
    fi
done

for dir in "$repo"/skills/*/; do
    name="$(basename "$dir")"
    path="$claude/$name"
    if [ ! -e "$path" ] && [ ! -L "$path" ]; then
        ln -s "../../.agents/skills/$name" "$path"
        echo "linked $name"
    elif [ "$(readlink -f "$path")" != "$repo/skills/$name" ]; then
        echo "kept your own $name"
    fi
done
