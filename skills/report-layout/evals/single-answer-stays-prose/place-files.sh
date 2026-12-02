#!/usr/bin/env bash
set -eu
# Reuses the status-report exports.
cp -R "$(dirname "$0")/../../../status-report/evals/first-report-workstream-and-people/files/." .
