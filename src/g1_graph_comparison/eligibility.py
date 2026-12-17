"""Metadata checks for a real normal/failure comparison review."""

from dataclasses import dataclass, fields


@dataclass(frozen=True)
class ComparisonKey:
    action_id: str
    phase_id: str
    window_definition_id: str
    cohort_conditions_id: str
    contract_revision: str
    engine_revision: str
    profile_sha256: str
    layout_id: str


@dataclass(frozen=True)
class RunEvidence:
    category: str
    verified_logs: bool
    key: ComparisonKey
    valid_episodes: int
    observed_signals: frozenset[str]


def eligibility_issues(normal: RunEvidence, failure: RunEvidence) -> tuple[str, ...]:
    """Report gaps in already-reviewed metadata for the real comparison cohort."""
    issues = []
    for side, run, category in (
        ("normal", normal, "REAL_G1_SUCCESS"),
        ("failure", failure, "REAL_G1_FAILURE"),
    ):
        if run.category != category or not run.verified_logs:
            issues.append(f"{side}: verified {category} logs required")
        if run.valid_episodes < 1:
            issues.append(f"{side}: no valid episodes")
    for field in fields(ComparisonKey):
        normal_value = getattr(normal.key, field.name)
        failure_value = getattr(failure.key, field.name)
        if not normal_value or normal_value != failure_value:
            issues.append(f"missing or unmatched {field.name}")
    if not normal.observed_signals & failure.observed_signals:
        issues.append("no common observed signals")
    return tuple(issues)
