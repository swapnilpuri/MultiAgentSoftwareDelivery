"""Provenance recognition remains limited to exact fields, paths and finding type."""

import pytest

from scripts.scan_secrets import reviewed_hash_metadata


@pytest.mark.parametrize(
    ("path", "field"),
    [
        ("docs/autonomous-execution/execution-manifest.json", "prior_receipt_sha256"),
        ("docs/autonomous-execution/execution-manifest.json", "candidate_commit"),
        ("docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v1.json", "source_sha256_utf8_lf"),
        ("docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v2.json", "source_sha256_utf8_lf"),
        ("docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v3.json", "source_sha256_utf8_lf"),
        ("docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v4.json", "source_sha256_utf8_lf"),
        (
            "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v4.json",
            "c3_predecessor_receipt_sha256",
        ),
        ("docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v4.json", "c3_agent_commit"),
    ],
)
def test_explicit_g3_provenance_fields(path, field):
    line = '  "' + field + '": "' + "a" * 64 + '",'
    assert reviewed_hash_metadata(path, line, "Hex High Entropy String")
    assert not reviewed_hash_metadata(path, line, "Secret Keyword")
    assert not reviewed_hash_metadata("unrelated.json", line, "Hex High Entropy String")
    assert not reviewed_hash_metadata(
        path, line.replace(field, "credential"), "Hex High Entropy String"
    )
    assert not reviewed_hash_metadata(
        path, line.replace("a" * 64, "not-a-digest"), "Hex High Entropy String"
    )
