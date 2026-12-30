from harbor_portal.publish_gate import check_publish_gate, is_searchable, parse_frontmatter

VALID_DOC = """---
doc_id: HS-POL-999
title: 샘플 정책서
revision: Rev.1.0
owner_dept: 제품기획팀
status: PUBLISHED
valid_from: 2026-11-01
author: 홍길동
approver: 김태훈
audience: PUBLIC_CS, INTERNAL_OPS
impact_checked: true
---
## 제1조 [PUBLIC_CS]
일반 정책 내용입니다.

## 제2조 [INTERNAL_OPS]
운영팀 복구 티켓(OPS-REC-XXXX) 절차입니다.
"""


def test_parse_frontmatter_extracts_metadata_and_body() -> None:
    meta, body = parse_frontmatter(VALID_DOC)
    assert meta["doc_id"] == "HS-POL-999"
    assert meta["status"] == "PUBLISHED"
    assert "OPS-REC-XXXX" in body


def test_is_searchable_excludes_retired() -> None:
    assert is_searchable({"status": "PUBLISHED"}) is True
    assert is_searchable({"status": "RETIRED"}) is False
    assert is_searchable({"status": "DRAFT"}) is False


def test_publish_gate_passes_valid_document() -> None:
    result = check_publish_gate(VALID_DOC)
    assert result.passed is True
    assert result.errors == []


def test_publish_gate_blocks_missing_metadata() -> None:
    doc = """---
doc_id: HS-POL-999
author: 홍길동
approver: 김태훈
impact_checked: true
---
본문
"""
    result = check_publish_gate(doc)
    assert result.passed is False
    assert any("BLOCK-1" in e for e in result.errors)


def test_publish_gate_blocks_self_approval() -> None:
    doc = VALID_DOC.replace("approver: 김태훈", "approver: 홍길동")
    result = check_publish_gate(doc)
    assert result.passed is False
    assert any("BLOCK-2" in e for e in result.errors)


def test_publish_gate_blocks_untagged_internal_ops() -> None:
    doc = VALID_DOC.replace("audience: PUBLIC_CS, INTERNAL_OPS", "audience: PUBLIC_CS").replace("[INTERNAL_OPS]", "")
    result = check_publish_gate(doc)
    assert result.passed is False
    assert any("BLOCK-3" in e for e in result.errors)


def test_publish_gate_blocks_missing_impact_checklist() -> None:
    doc = VALID_DOC.replace("impact_checked: true", "impact_checked: false")
    result = check_publish_gate(doc)
    assert result.passed is False
    assert any("BLOCK-4" in e for e in result.errors)
