#!/usr/bin/env python3
"""Enterprise SLI/SLO Error Budget & Burn-Rate Calculator."""

from dataclasses import dataclass
import json
import sys


@dataclass
class SLOReport:
    service: str
    slo_target: float
    total_requests: int
    failed_requests: int
    availability_pct: float
    error_budget_total_pct: float
    error_budget_consumed_pct: float
    error_budget_remaining_pct: float
    release_gate_status: str


def calculate_error_budget(
    service: str, slo_target: float, total_requests: int, failed_requests: int
) -> SLOReport:
    if total_requests <= 0:
        raise ValueError("total_requests must be positive")
    if failed_requests < 0 or failed_requests > total_requests:
        raise ValueError("failed_requests must be between 0 and total_requests")

    availability = ((total_requests - failed_requests) / total_requests) * 100.0
    allowed_error_rate = (100.0 - slo_target) / 100.0
    actual_error_rate = failed_requests / total_requests

    consumed_pct = (actual_error_rate / allowed_error_rate) * 100.0 if allowed_error_rate > 0 else 100.0
    remaining_pct = max(0.0, 100.0 - consumed_pct)
    gate_status = "ALLOW_RELEASE" if remaining_pct >= 10.0 else "FREEZE_RELEASES_RELIABILITY_SPRINT"

    return SLOReport(
        service=service,
        slo_target=slo_target,
        total_requests=total_requests,
        failed_requests=failed_requests,
        availability_pct=round(availability, 4),
        error_budget_total_pct=round(100.0 - slo_target, 4),
        error_budget_consumed_pct=round(consumed_pct, 2),
        error_budget_remaining_pct=round(remaining_pct, 2),
        release_gate_status=gate_status,
    )


if __name__ == "__main__":
    report = calculate_error_budget(
        service="payments-api",
        slo_target=99.95,
        total_requests=10_000_000,
        failed_requests=1_850,
    )
    print(json.dumps(report.__dict__, indent=2))
    sys.exit(0 if report.release_gate_status == "ALLOW_RELEASE" else 2)
