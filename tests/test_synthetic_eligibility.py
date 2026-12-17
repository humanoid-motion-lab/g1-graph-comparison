from dataclasses import replace

from g1_graph_comparison.eligibility import ComparisonKey, RunEvidence, eligibility_issues

KEY = ComparisonKey(
    "fixture_action",
    "fixture_phase",
    "fixture_window",
    "fixture_conditions",
    "fixture_contract",
    "fixture_engine",
    "a" * 64,
    "fixture_layout",
)
# Fabricated metadata exercises the branches for verified real cohort categories.
NORMAL = RunEvidence("REAL_G1_SUCCESS", True, KEY, 2, frozenset({"fixture_signal"}))
FAILURE = replace(NORMAL, category="REAL_G1_FAILURE")


def test_compatible_fixture_metadata():
    assert eligibility_issues(NORMAL, FAILURE) == ()


def test_synthetic_and_evidence_only_runs_are_ineligible():
    normal = replace(NORMAL, category="SYNTHETIC_FIXTURE")
    failure = replace(FAILURE, verified_logs=False)
    assert eligibility_issues(normal, failure) == (
        "normal: verified REAL_G1_SUCCESS logs required",
        "failure: verified REAL_G1_FAILURE logs required",
    )


def test_mismatched_profile_and_missing_coverage():
    failure = replace(
        FAILURE, key=replace(KEY, profile_sha256="b" * 64),
        valid_episodes=0, observed_signals=frozenset(),
    )
    assert eligibility_issues(NORMAL, failure) == (
        "failure: no valid episodes",
        "missing or unmatched profile_sha256",
        "no common observed signals",
    )
