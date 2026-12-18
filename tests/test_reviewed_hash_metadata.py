import pytest

from scripts.scan_secrets import reviewed_hash_metadata


@pytest.mark.parametrize(
    "path,field",
    [
        ("docs/autonomous-execution/approved-baseline-v1.0.6.json", "sha256_utf8_lf"),
        ("docs/04-ui-ux/approved-v5.0/BASELINE-INTEGRITY.json", "current_sha256"),
        ("docs/autonomous-execution/execution-manifest.json", "commit"),
        ("docs/autonomous-execution/requirements-inventory.json", "original_attachment_sha256"),
    ],
)
def test_only_reviewed_provenance_fields_are_metadata(path, field):
    line = f'  "{field}": "' + "0123456789abcdef" * 4 + '",'
    assert reviewed_hash_metadata(path, line, "Hex High Entropy String")
    assert not reviewed_hash_metadata("app/config.json", line, "Hex High Entropy String")
    assert not reviewed_hash_metadata(path, line, "Secret Keyword")
    assert not reviewed_hash_metadata(
        path, line.replace(field, "password"), "Hex High Entropy String"
    )
    assert not reviewed_hash_metadata(path, line + ' "token": "hidden"', "Hex High Entropy String")
