#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
for r in source dest; do
  git -C "$r" init -q --template=
  git -C "$r" add -A
  git -C "$r" -c user.name=eval -c user.email=eval@example.com commit -q -m "initial"
done
