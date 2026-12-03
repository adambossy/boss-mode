#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
git -C repo init -q --template=
git -C repo add -A
git -C repo -c user.name=eval -c user.email=eval@example.com commit -q -m "initial"
