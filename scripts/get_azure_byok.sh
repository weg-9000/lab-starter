#!/usr/bin/env bash
set -euo pipefail

# === 강사 사전 설정 ===
SUBSCRIPTION_ID="c3a31ae6-abcf-4da8-9787-943e7ec97c87"
RG="sesac-1230"
FOUNDRY_RES="foundry1230"
DEPLOY_A="gpt-4.1"
DEPLOY_B="gpt-4.1-2"
# ======================

GROUP_RAW="${1:-}"
GROUP="$(printf '%s' "$GROUP_RAW" | tr '[:lower:]' '[:upper:]')"

case "$GROUP" in
  A) DEPLOYMENT="$DEPLOY_A"; KEY_FIELD="key1" ;;
  B) DEPLOYMENT="$DEPLOY_B"; KEY_FIELD="key2" ;;
  *)
    echo "사용법: bash scripts/get_azure_byok.sh A  (또는 B)"
    exit 1
    ;;
esac

if ! az account show >/dev/null 2>&1; then
  echo "[1/2] Azure 로그인을 진행합니다. 아래 링크와 코드를 브라우저에 입력하세요."
  az login --use-device-code --output none
fi

echo "[2/2] ${GROUP}조 Azure BYOK 정보를 불러옵니다..."
ENDPOINT=$(az cognitiveservices account show \
  --subscription "$SUBSCRIPTION_ID" \
  -n "$FOUNDRY_RES" -g "$RG" \
  --query 'properties.endpoints."OpenAI Language Model Instance API" || properties.endpoint' \
  -o tsv)

API_KEY=$(az cognitiveservices account keys list \
  --subscription "$SUBSCRIPTION_ID" \
  -n "$FOUNDRY_RES" -g "$RG" \
  --query "$KEY_FIELD" -o tsv)

echo ""
echo "=========================================="
echo "  [12/30 ${GROUP}조 Azure BYOK 등록 정보]"
echo "  Endpoint   : $ENDPOINT"
echo "  Deployment : $DEPLOYMENT"
echo "  API Key    : $API_KEY"
echo "=========================================="
echo "※ 위 값은 Chat: Manage Language Models 화면에만 입력하고 코드/GitHub에 저장하지 마세요."
