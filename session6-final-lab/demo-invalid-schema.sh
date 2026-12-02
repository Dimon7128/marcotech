#!/usr/bin/env bash
set -euo pipefail

# Usage: ./demo-invalid-schema.sh [frontend-url]
base_url="${1:-http://127.0.0.1:${FRONTEND_PORT:-8080}}"

echo 'Sending invalid request schema: {"message":123}'
echo 'The message field must be a string. Expected response: HTTP 422.'
curl --silent --show-error --include --max-time 15 \
  --header 'Content-Type: application/json' \
  --data '{"message":123}' \
  "${base_url%/}/api/predict"
printf '\n'
