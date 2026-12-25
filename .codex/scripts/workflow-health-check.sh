#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
exec bash .ai/scripts/workflow-health-check.sh "$@"
