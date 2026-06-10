#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

cd "$ROOT_DIR/apps/frontend"
npm run lint
npm run build

cd "$ROOT_DIR/apps/backend"
./gradlew test

cd "$ROOT_DIR/apps/ml-service"
if [[ ! -d .venv ]]; then
  python3.12 -m venv .venv
fi
.venv/bin/pip install -r requirements.txt
.venv/bin/pytest
