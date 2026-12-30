---
doc_id: HS-OPS-001
title: 사내 문서 등록·승인·발행 운영 가이드
revision: Rev.3.0
owner_dept: 제품기획팀 / 서비스운영(Ops)팀
status: PUBLISHED
valid_from: 2026-11-15
author: 정유진
approver: 김태훈
audience: INTERNAL_OPS
impact_checked: true
---
# [HS-OPS-001] 사내 문서 등록·승인·발행 운영 가이드 [INTERNAL_OPS]

## 제1조 (문서 등록 필수 메타데이터)
문서번호, 개정번호, 시행일, 담당팀, 승인자, 열람 등급 6항목 필수.

## 제2조 (개정 상태 전이 및 승인 대기 큐)
`DRAFT` -> `PENDING_APPROVAL` -> `PUBLISHED` -> `RETIRED` 4단계 상태 전이 및 감사 로그 영구 기록.

## 제3조 (발행 차단 조건, Publish Gate)
1. 필수 메타데이터 6항목 누락
2. 작성자 본인 자가 승인 시도
3. `INTERNAL_OPS` 전용 절 존재 시 접근권한 태그 누락
4. 영향도 체크리스트 미작성

## 제4조 (구버전 문서 검색 제외 원칙)
`RETIRED` 상태 문서는 기본 검색에서 제외하며 감사 시에만 `historical` 모드로 조회한다.
