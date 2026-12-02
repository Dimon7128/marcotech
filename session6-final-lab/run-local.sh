#!/usr/bin/env bash
set -euo pipefail

# Usage: ./run-local.sh [image-tag]
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
registry="295257193777.dkr.ecr.eu-west-3.amazonaws.com"
export IMAGE_TAG="${1:-latest}"

for tool in aws docker; do
  command -v "$tool" >/dev/null || { echo "Install $tool before running this script." >&2; exit 1; }
done
docker compose version >/dev/null
docker info >/dev/null

echo "Logging in to ECR..."
aws ecr get-login-password --region eu-west-3 \
  | docker login --username AWS --password-stdin "$registry"

echo "Pulling perfect_ml_model:$IMAGE_TAG..."
docker compose -f "$script_dir/compose.yaml" pull model-api

echo "Starting the API and UI..."
docker compose -f "$script_dir/compose.yaml" up --build --wait --wait-timeout 120

printf '\nUI ready: http://localhost:%s\n' "${FRONTEND_PORT:-8080}"
printf 'Stop: docker compose -f "%s/compose.yaml" down\n' "$script_dir"
