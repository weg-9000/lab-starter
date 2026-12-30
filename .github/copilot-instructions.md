# Harbor Software Engineering & Policy Guidelines

이 리포지토리는 하버소프트웨어(Harbor Software)의 사내 정책 포털 및 지식검색 챗봇 실습용 코드베이스입니다.
모든 코드 제안, 테스트, 문서 수정 시 아래 규칙을 반드시 준수합니다.

## 1. 권한 경계 (`PUBLIC_CS` vs `INTERNAL_OPS`)
- `PUBLIC_CS` 컨텍스트에서는 `INTERNAL_OPS` 태그가 붙은 문단(72시간 Soft-Delete 2인 승인 복구 `OPS-REC-XXXX`, `QUARANTINE` 보안 격리 절차, ±10% 요금 일괄 조정 한도)을 절대 노출하거나 인용하지 않습니다.
- `RETIRED` 상태의 정책 문서는 기본 검색 인덱스에서 반드시 제외합니다.

## 2. 결정론적 계산 및 4대 확약 금지
- 중도 해지 위약금(`HS-POL-002`) 및 복구 필요 스토리지(`HS-POL-001`)는 LLM 암산에 맡기지 않고 `harbor_portal.calculators`의 순수 함수로 계산합니다.
- 위약금 면제, SLA 보상, 보안 예외, 72시간 초과 복구는 절대 확약하지 않고 전용 이관 큐(`BILL-EX`, `OPS-REC`, `SEC-INC`, `PRD-QNA`)로 라우팅합니다.

## 3. 문서 발행 게이트 (`HS-OPS-001`)
- 정책 문서는 필수 메타데이터 6항목(`doc_id`, `title`, `revision`, `owner_dept`, `status`, `valid_from`), 작성자·승인자 분리, `INTERNAL_OPS` 태깅, 영향도 체크리스트를 통과해야 발행됩니다.

## 4. 코드·테스트 컨벤션
- Python 3.11+ 타입 힌트를 사용하고, 외부 네트워크 호출 없는 순수 단위 테스트를 `tests/`에 추가합니다.
- PR 본문에는 반드시 Linear 이슈 키(`Fixes MSA-XX`)를 기입합니다.
