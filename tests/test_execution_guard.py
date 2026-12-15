"""Recovery failures must deny actions without modifying any candidate repository."""

import copy
import json
import shutil

import pytest

from scripts import execution_guard as guard


@pytest.fixture
def documents():
    return tuple(
        json.loads((guard.ROOT / guard.DIRECTORY / name).read_text(encoding="utf-8"))
        for name in (
            "approved-baseline-v1.0.6.json",
            "execution-manifest.json",
            "requirements-inventory.json",
        )
    )


def test_current_checkpoint_and_clean_baseline():
    assert guard.verify_checkpoint()["baseline_id"] == "MASD-v1.0.6-2026-12-14"
    result = guard.verify_action("central", "inspect")
    assert result["repository"] == "swapnilpuri/MultiAgentSoftwareDelivery"


@pytest.mark.parametrize(
    "mutation",
    [
        lambda b, m, i: m.update(schema_version="1.0-draft"),
        lambda b, m, i: m.update(baseline_revision=0),
        lambda b, m, i: m.update(historical_progress_imported=True),
        lambda b, m, i: m.update(runtime_dispatch_enabled=True),
        lambda b, m, i: m.update(product_execution_authority_issued=True),
        lambda b, m, i: m.update(external_orchestrator_publication_allowed=True),
        lambda b, m, i: b["repositories"][0].update(approved_commit="0" * 40),
        lambda b, m, i: b["repositories"][0].update(local_directory="fpae-g1-central"),
        lambda b, m, i: b["repositories"].append(copy.deepcopy(b["repositories"][0])),
        lambda b, m, i: b.update(authority_sources=[]),
        lambda b, m, i: b["restrictions"].update(paid_provider_calls=True),
        lambda b, m, i: b["restrictions"].pop("automatic_merge"),
        lambda b, m, i: b.update(quarantine=[]),
        lambda b, m, i: b["quarantine"][0].update(actions_forbidden=[]),
        lambda b, m, i: m["packages"][0].update(completion_credit=True),
        lambda b, m, i: m["packages"][0].update(dependencies=["absent"]),
        lambda b, m, i: m["packages"][0].update(dependencies=["integrated-demonstration"]),
        lambda b, m, i: i["fpa_requirements"].pop(),
        lambda b, m, i: i.update(legacy_sources=[]),
        lambda b, m, i: i.update(obligation_sources=[]),
        lambda b, m, i: m["packages"][0].update(legacy_requirement_sources=[]),
        lambda b, m, i: m.update(obligations=[]),
    ],
)
def test_stale_or_weakened_authority_is_denied(documents, mutation):
    mutation(*documents)
    with pytest.raises(guard.BaselineRejected):
        guard.validate_documents(*documents)


@pytest.mark.parametrize("role,action", [("central", "merge"), ("orchestrator", "edit")])
def test_protected_actions_and_quarantine_cannot_be_reinterpreted(role, action):
    with pytest.raises(guard.BaselineRejected):
        guard.verify_action(role, action)


def test_exact_head_prevents_action_after_source_change():
    with pytest.raises(guard.BaselineRejected, match="Source changed"):
        guard.verify_action("central", "edit", expected_head="0" * 40)


@pytest.mark.parametrize(
    "relative",
    [
        "docs/autonomous-execution/authority/recovery-v1.0.6.md",
        "docs/autonomous-execution/requirements-inventory.json",
        "docs/autonomous-execution/historical/accepted-R1_2A_HANDOFF.md",
    ],
)
def test_retained_source_tampering_is_denied(tmp_path, relative):
    shutil.copytree(guard.ROOT / "docs", tmp_path / "docs")
    path = tmp_path / relative
    path.write_text(path.read_text(encoding="utf-8") + "\nchanged\n", encoding="utf-8")
    with pytest.raises((guard.BaselineRejected, ValueError)):
        guard.verify_checkpoint(tmp_path)


def test_uncommitted_publication_is_denied_without_remote_action():
    with pytest.raises(guard.BaselineRejected, match="clean committed head"):
        guard.verify_action("central", "feature_publish")
