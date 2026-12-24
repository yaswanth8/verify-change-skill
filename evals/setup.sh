#!/bin/sh
# Usage: evals/setup.sh <fixture> <empty dir>. Commits base/, then lays change/ over it uncommitted.
set -e
src="$(cd "$(dirname "$0")" && pwd)/files/$1"
mkdir -p "$2" && cp -R "$src/base/." "$2" && cd "$2"
git init -q && git add -A && git -c user.name=eval -c user.email=eval@example.com commit -qm "base"
cp -R "$src/change/." .
