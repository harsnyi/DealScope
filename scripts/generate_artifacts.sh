#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

TF="$ROOT/terraform/terraform-outputs.json"
TEMPLATES="$ROOT/artifacts"
OUT_ANSIBLE="$ROOT/ansible/inventory.yaml"
OUT_AIRFLOW_ENV="$ROOT/airflow/.env_prod"

render() {
  local tpl=$1 out=$2
  sed \
    -e "s|{{ postgres_public_ip }}|$(jq -r '.postgres_public_ip.value' "$TF")|g" \
    -e "s|{{ postgres_private_ip }}|$(jq -r '.postgres_private_ip.value' "$TF")|g" \
    -e "s|{{ airflow_public_ip }}|$(jq -r '.airflow_public_ip.value' "$TF")|g" \
    -e "s|{{ ansible_key }}|/Users/harsnyi/.ssh/airflow-key.pem|g" \
    "$tpl" > "$out"
}

render "$TEMPLATES/inventory.yaml.tpl" "$OUT_ANSIBLE"
render "$TEMPLATES/airflow.env.tpl" "$OUT_AIRFLOW_ENV"

echo "✅ artifacts rendered"
