"""HS-POL-001 및 HS-POL-002 결정론적 계산 모듈."""

from __future__ import annotations

import math


def calc_restore_storage_gb(used_gb: float) -> int:
    """HS-POL-001 Rev.2.3 제2조: 사용량의 2배를 10GB 단위로 올림."""
    if used_gb < 0:
        raise ValueError("used_gb must be non-negative")
    if used_gb == 0:
        return 0
    return int(math.ceil((used_gb * 2) / 10.0) * 10)


def calc_termination_penalty(total_discount_krw: int, remaining_base_fee_krw: int) -> dict[str, int | str]:
    """HS-POL-002 Rev.1.8 제3조: 누적 할인액 + 잔여 기본요금의 20% (항목명: 변경 요금)."""
    if total_discount_krw < 0 or remaining_base_fee_krw < 0:
        raise ValueError("Amounts must be non-negative")
    penalty = total_discount_krw + int(round(remaining_base_fee_krw * 0.2))
    return {
        "penalty_krw": penalty,
        "billing_item": "변경 요금",
        "citation": "HS-POL-002 Rev.1.8 제3조",
    }
