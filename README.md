# Harbor Software Starter Kit (`ms-ai-en`)

`[Microsoft] AI 엔지니어(프로젝트 집중형)` 9일 실습(하버소프트웨어 사내 제품 정책·운영 매뉴얼 포털 및 임직원 지식검색 챗봇) 공식 스타터 킷입니다.

## 빠른 시작

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -v
python -m harbor_portal.publish_gate docs/policies
```

## 12/30 실습 계정 · 모델 역할 분리 (v6.7)

- **코드 자동완성(Completions)**: 개인 GitHub 계정 **Copilot Free** 기본 기능 사용
- **Chat · Ask · Plan · Agent · 로컬 셀프 리뷰**: VS Code `Chat: Manage Language Models`에서 강사 제공 **Azure AI 저가 모델(BYOK)** 연결
- **PR 자동 AI 리뷰**: GitHub 저장소 Secrets(`AZURE_AI_API_KEY`, `AZURE_AI_ENDPOINT`) 등록 후 `.github/workflows/ai-pr-review.yml` 실행
- **보안 수칙**: Public 저장소에 API 키·`.env` 커밋 엄금, 강의 종료 직후 저장소 Secrets 삭제

## 리포지토리 구조

- `.github/copilot-instructions.md`: 팀 코딩·정책·권한 분리 규칙 (12/30 Basic `MSA-2`)
- `.github/workflows/ai-pr-review.yml`: Azure AI API 기반 PR 자동 1차 리뷰 워크플로 (12/30 `MSA-2`·`MSA-3`)
- `.github/workflows/pr-gate.yml`: PR 자동 테스트 및 정책 발행 게이트 CI (12/30 Advanced `MSA-3`)
- `docs/policies/`: 하버소프트웨어 공식 정책·운영 문서 4종 (`HS-POL-001/002`, `HS-OPS-001/002`)
- `src/harbor_portal/publish_gate.py`: `HS-OPS-001` 4대 발행 차단 조건 검증기
- `src/harbor_portal/calculators.py`: 복구 용량(`HS-POL-001`)·위약금(`HS-POL-002`) 결정론적 계산 모듈

## 교시별 실습 파일 (루트)

- `3교시/경계케이스_가이드.md`: 경계 케이스 가이드
- `5교시/결함샘플_publish_gate_buggy.py`: 이중 리뷰 결함 샘플
- `5교시/리뷰판정_기록양식.md`: 리뷰 판정 기록 양식
- `7교시/deploy-azure.yml`: Azure 배포 워크플로 템플릿 (실습에서 `.github/workflows/`로 이동)
- `7교시/oidc_cli_참고.sh`: OIDC 연결 참고 스크립트
- `8교시/az_명령어/`: az 명령어 모음집
- `8교시/팀협업규칙_체크리스트.md`: 팀 협업 규칙 체크리스트
- `app.py`: Azure App Service 배포용 health 엔드포인트 앱 (시작 명령 `python app.py`)

## Linear 연동 규칙

- 모든 PR 본문에 `Fixes MSA-XX`를 포함해 Linear 이슈 상태를 자동 전환합니다.
- 매일 종료 30분 전(18:00) Linear `ms-ai-en` 프로젝트 Status Update에 `오늘 완료 / 블로커 / 내일 계획` 3줄을 기록합니다.
