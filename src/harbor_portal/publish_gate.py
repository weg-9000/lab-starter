"""HS-OPS-001 Rev.3.0 사내 정책 문서 발행 게이트 검증기."""

from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path

REQUIRED_METADATA = ("doc_id", "title", "revision", "owner_dept", "status", "valid_from")
VALID_STATUSES = ("DRAFT", "PENDING_APPROVAL", "PUBLISHED", "RETIRED")
INTERNAL_KEYWORDS = ("OPS-REC-XXXX", "Soft-Delete", "QUARANTINE", "±10%")


@dataclass
class GateResult:
    passed: bool
    errors: list[str] = field(default_factory=list)


def parse_frontmatter(markdown_text: str) -> tuple[dict[str, str], str]:
    lines = markdown_text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, markdown_text
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, markdown_text

    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"').strip("'")
    body = "\n".join(lines[end_idx + 1 :])
    return meta, body


def is_searchable(meta: dict[str, str]) -> bool:
    """HS-OPS-001 제4조: RETIRED 상태 문서는 기본 검색에서 제외."""
    return meta.get("status", "").upper() == "PUBLISHED"


def check_publish_gate(markdown_text: str) -> GateResult:
    """HS-OPS-001 제3조 4대 차단 조건 검증."""
    meta, body = parse_frontmatter(markdown_text)
    errors: list[str] = []

    # 1. 필수 메타데이터 6항목 누락
    missing = [key for key in REQUIRED_METADATA if not meta.get(key)]
    if missing:
        errors.append(f"BLOCK-1 필수 메타데이터 누락: {', '.join(missing)}")

    status = meta.get("status", "").upper()
    if status and status not in VALID_STATUSES:
        errors.append(f"BLOCK-1 유효하지 않은 상태값: {status}")

    # 2. 작성자 본인 승인 차단
    author = meta.get("author", "").strip()
    approver = meta.get("approver", "").strip()
    if not author or not approver or author == approver:
        errors.append("BLOCK-2 작성자 본인 승인 금지 (author와 approver가 서로 달라야 함)")

    # 3. INTERNAL_OPS 본문 포함 시 태깅 누락 차단
    has_internal_content = any(kw in body for kw in INTERNAL_KEYWORDS)
    audience = meta.get("audience", "")
    has_internal_tag = "INTERNAL_OPS" in audience and "INTERNAL_OPS" in body
    if has_internal_content and not has_internal_tag:
        errors.append("BLOCK-3 내부 운영 키워드 포함 문서에 INTERNAL_OPS 태깅 누락")

    # 4. 영향도 체크리스트 미작성 차단
    if meta.get("impact_checked", "").lower() != "true":
        errors.append("BLOCK-4 영향도 체크리스트 미작성 (impact_checked: true 필요)")

    return GateResult(passed=len(errors) == 0, errors=errors)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python -m harbor_portal.publish_gate <policy_dir_or_file>")
        return 2
    target = Path(argv[1])
    files = sorted(target.glob("*.md")) if target.is_dir() else [target]
    if not files:
        print(f"No markdown files found in {target}")
        return 1

    failed = False
    for path in files:
        result = check_publish_gate(path.read_text(encoding="utf-8"))
        if result.passed:
            print(f"[PASS] {path.name}")
        else:
            failed = True
            print(f"[FAIL] {path.name}")
            for err in result.errors:
                print(f"  - {err}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
