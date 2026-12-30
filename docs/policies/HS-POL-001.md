---
doc_id: HS-POL-001
title: Harbor DataHub 제품 운영 및 데이터 관리 정책서
revision: Rev.2.3
owner_dept: 제품기획팀 / 서비스운영(Ops)팀
status: PUBLISHED
valid_from: 2026-11-01
author: 박서준
approver: 김태훈
audience: PUBLIC_CS, INTERNAL_OPS
impact_checked: true
---
# [HS-POL-001] Harbor DataHub 제품 운영 및 데이터 관리 정책서

## 제1조 (워크스페이스 생성 및 플랜 전환) [PUBLIC_CS]
1. 신규 워크스페이스는 Standard(단일 인스턴스) 또는 Enterprise(고가용성 클러스터, 3노드 이상 홀수 구성) 플랜으로 생성할 수 있다.
2. Standard에서 Enterprise로의 업그레이드는 콘솔에서 즉시 신청할 수 있으며, 무중단 전환을 기본으로 한다.
3. **역전환 불가 원칙**: Enterprise(고가용성)에서 Standard(단일 인스턴스)로의 다운그레이드(역전환)는 콘솔에서 지원하지 않는다.

## 제2조 (자동 스냅샷 백업 및 복원) [PUBLIC_CS]
1. 자동 스냅샷은 매일 1회 01:00 ~ 05:00(KST) 사이 무작위 배정된다.
2. 스냅샷 보관 주기는 Standard 7일, Enterprise 최대 30일까지 설정할 수 있다.
3. **복원 저장공간 산정 규칙**: 원본 사용량의 2배를 10GB 단위로 올림한 값으로 산정한다.

## 제3조 (환경 프로파일 적용 및 재시작) [PUBLIC_CS]
1. 프로파일 이름은 영문 소문자·숫자·하이픈(-)만 허용한다(최대 40자).
2. 정적 파라미터 변경 시 약 30~90초간 일시적 연결 끊김이 발생할 수 있다.

## 제4조 (사용자 역할 기반 접근권한, RBAC) [PUBLIC_CS]
1. 접근권한은 Owner, Editor, Viewer 3개 역할로만 부여한다.

## 제5조 (미결 항목, Open Items) [PUBLIC_CS]
1. **[미결-01] 고객향 실시간 임계치 알람 웹훅 기능**: 차기 버전(v3.0) 이월 검토 중(미확정).
2. **[미결-02] 감사 로그 고객 직접 삭제 기능**: 보안 컴플라이언스 검토 중(미확정).

## 제6조 (운영팀 긴급 예외 처리 절차) [INTERNAL_OPS]
1. 삭제 요청 후 72시간 이내에 한해 백오피스 Soft-Delete 버킷에서 복구할 수 있다.
2. 서비스운영팀 2인 교차 승인 티켓(`OPS-REC-XXXX`) 발행 후 백오피스 전용 CLI로 수행한다.

## 제7조 (보안 사고 시 강제 격리 절차) [INTERNAL_OPS]
1. 비정상 대량 트래픽 또는 침해 의심 워크스페이스는 네트워크 격리 태그(`QUARANTINE`)를 적용한다.
2. 격리 해제는 보안팀장 서면 승인 없이 서비스운영팀 단독으로 실행할 수 없다.
