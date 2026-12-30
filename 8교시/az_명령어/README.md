# Azure CLI 명령 이력

아래는 이번 세션에서 사용한 명령을 실행 순서대로 정리한 기록입니다. **재실행용 스크립트가 아닙니다.** 로그인 및 리소스 생성 명령은 다시 실행하면 인증을 요구하거나 기존 리소스 변경을 시도할 수 있습니다.

## 1. 설치 확인 및 로그인

```bash
az version
```

```bash
az login
```

## 2. Azure 계정 및 기존 리소스 확인

```bash
az account show --query '{state:state,environment:environmentName,subscriptionId:id}' -o json
```

```bash
az group show -n rg-ms-ai-en-harbor --query '{name:name,location:location}' -o json 2>/dev/null || true
```

```bash
az identity show -g rg-ms-ai-en-harbor -n id-harbor-github-oidc --query '{name:name,location:location}' -o json 2>/dev/null || true
```

```bash
az webapp show -g rg-ms-ai-en-harbor -n app-harbor-portal-demo --query '{name:name,location:location,kind:kind}' -o json 2>/dev/null || true
```

```bash
az appservice plan list --query "[].{name:name,resourceGroup:resourceGroup,sku:sku.name,location:location}" -o table
```

```bash
az appservice list-locations --sku F1 --query "[?name=='Korea Central'].{name:name,available:available}" -o json
```

```bash
az webapp list --query "[?name=='app-harbor-portal-demo'].{name:name,resourceGroup:resourceGroup}" -o json
```

```bash
az webapp check-name --name app-harbor-portal-demo --query '{name:name,available:available,reason:reason,message:message}' -o json
```

> `az webapp check-name`은 이 환경의 Azure CLI에서 지원되지 않아 실패했습니다.

## 3. 리소스 생성

```bash
az group create --name rg-ms-ai-en-harbor --location koreacentral --query '{name:name,location:location,provisioningState:properties.provisioningState}' -o json
```

```bash
az appservice plan create --name asp-harbor-portal-demo --resource-group rg-ms-ai-en-harbor --location koreacentral --sku F1 --is-linux --query '{name:name,location:location,sku:sku.name,kind:kind,provisioningState:provisioningState}' -o json
```

```bash
az appservice plan show -g rg-ms-ai-en-harbor -n asp-harbor-portal-demo --query '{sku:sku,tags:tags,reserved:reserved}' -o json
```

```bash
az webapp create --name app-harbor-portal-demo --resource-group rg-ms-ai-en-harbor --plan asp-harbor-portal-demo --runtime 'PYTHON:3.11' --query '{name:name,location:location,state:state,hostnames:hostNames}' -o json
```

```bash
az identity create --resource-group rg-ms-ai-en-harbor --name id-harbor-github-oidc --location koreacentral --query '{name:name,location:location,provisioningState:provisioningState}' -o json
```

## 4. 역할 할당 및 OIDC 연합 자격 증명

아래 역할 할당은 현재 계정에 `Microsoft.Authorization/roleAssignments/write` 권한이 없어 실패했습니다.

```bash
principal_id=$(az identity show --resource-group rg-ms-ai-en-harbor --name id-harbor-github-oidc --query principalId -o tsv) && app_scope=$(az webapp show --resource-group rg-ms-ai-en-harbor --name app-harbor-portal-demo --query id -o tsv) && az role assignment create --assignee-object-id "$principal_id" --assignee-principal-type ServicePrincipal --role 'Website Contributor' --scope "$app_scope" --query '{role:roleDefinitionName,scope:scope}' -o json
```

```bash
az identity federated-credential create --name gh-main-branch --identity-name id-harbor-github-oidc --resource-group rg-ms-ai-en-harbor --issuer 'https://token.actions.githubusercontent.com' --subject 'repo:weg-9000@192055754/lab-starter@1516097759:ref:refs/heads/main' --audience 'api://AzureADTokenExchange' --query '{name:name,issuer:issuer,subject:subject,audiences:audiences}' -o json
```

## 5. 생성 결과 확인

```bash
az group show -n rg-ms-ai-en-harbor --query '{name:name,location:location,state:properties.provisioningState}' -o json
```

```bash
az appservice plan show -g rg-ms-ai-en-harbor -n asp-harbor-portal-demo --query '{name:name,sku:sku.name,tier:sku.tier,location:location}' -o json
```

```bash
az webapp show -g rg-ms-ai-en-harbor -n app-harbor-portal-demo --query '{name:name,state:state,host:defaultHostName}' -o json
```

```bash
az identity show -g rg-ms-ai-en-harbor -n id-harbor-github-oidc --query '{name:name,provisioningState:provisioningState}' -o json
```

```bash
az identity federated-credential show --name gh-main-branch --identity-name id-harbor-github-oidc --resource-group rg-ms-ai-en-harbor --query '{name:name,subject:subject,audiences:audiences}' -o json
```

```bash
az role assignment list --scope "$(az webapp show -g rg-ms-ai-en-harbor -n app-harbor-portal-demo --query id -o tsv)" --query "[?principalType=='ServicePrincipal' && roleDefinitionName=='Website Contributor'].{role:roleDefinitionName,principalType:principalType}" -o json
```
