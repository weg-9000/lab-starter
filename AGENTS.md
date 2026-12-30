# AGENTS.md (Harbor Software AI Agent Context)

이 문서는 VS Code Copilot Agent 및 코딩 에이전트가 저장소를 탐색할 때 참고하는 실행 컨텍스트입니다.

## 빠른 검증 명령어
- 단위 테스트: `pytest -v`
- 정책 문서 발행 게이트: `python -m harbor_portal.publish_gate docs/policies`

## 작업 원칙
1. 기능 구현 전 반드시 Plan 모드로 변경 파일 목록과 경계 케이스를 먼저 제시합니다.
2. `HS-POL-001`(복구 용량)과 `HS-POL-002`(위약금) 계산은 `src/harbor_portal/calculators.py`의 순수 함수로만 처리합니다.
3. `PUBLIC_CS` 경로에 `INTERNAL_OPS` 키워드(`OPS-REC-XXXX`, `Soft-Delete`, `QUARANTINE`, `±10%`)가 노출되지 않도록 방어합니다.
4. 시크릿 키, 토큰, 관리자 비밀번호를 코드나 테스트에 하드코딩하지 않습니다.
5. 하나의 PR은 하나의 Linear 이슈(`Fixes MSA-N`)와 1:1로 매핑되는 작은 단위를 유지합니다.
- Linear 도구 중 `SubmitToolFeedback` 호출 금지
