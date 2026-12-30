#!/usr/bin/env bash
# [참고·자동화용] 기본 실습은 Azure Portal Deployment Center(GUI)로 진행합니다.
# Entra ID 권한이 있는 강사/심화 팀이 CLI로 OIDC를 재현할 때 사용하는 스크립트입니다.

RG="rg-ms-ai-en-harbor"
LOC="koreacentral"
ID_NAME="id-harbor-github-oidc"
APP_NAME="app-harbor-portal-demo"
GH_ORG="ms-ai-en"
GH_REPO="lab-starter"

# 1. 리소스 그룹 및 사용자 할당 관리 ID 생성
az group create -n "$RG" -l "$LOC"
az identity create -g "$RG" -n "$ID_NAME" -l "$LOC"

# 2. 최소 권한(Website Contributor)만 Web App 범위에 부여
PRINCIPAL_ID=$(az identity show -g "$RG" -n "$ID_NAME" --query principalId -o tsv)
APP_ID=$(az webapp show -g "$RG" -n "$APP_NAME" --query id -o tsv)
az role assignment create --assignee "$PRINCIPAL_ID" --role "Website Contributor" --scope "$APP_ID"

# 3. GitHub Actions OIDC Federated Credential 등록
# 주의: 2026-07-15 이후 신규/이전 저장소는 불변 sub 클레임 형식을 반드시 확인하세요.
az identity federated-credential create \
  --name "gh-main-branch" \
  --identity-name "$ID_NAME" \
  --resource-group "$RG" \
  --issuer "https://token.actions.githubusercontent.com" \
  --subject "repo:${GH_ORG}/${GH_REPO}:ref:refs/heads/main" \
  --audience "api://AzureADTokenExchange"

# 4. [8교시 실습 종료 시 필수] 유료 과금 방지를 위한 리소스 그룹 삭제
# az group delete -n "$RG" --yes --no-wait
