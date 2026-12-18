"""A partial stage must not erase requirements or qualify the enclosing G3 gate."""

import copy
import json

import pytest

from scripts.validate_g3_coverage import DIRECTORY, ROOT, validate


def documents():
    return tuple(
        json.loads((ROOT / DIRECTORY / name).read_text(encoding="utf-8"))
        for name in (
            "G3_REQUIREMENTS_COVERAGE_v1.json",
            "requirements-inventory.json",
            "execution-manifest.json",
        )
    )


def test_full_inventory_preserves_open_gate():
    validate(*documents())


@pytest.mark.parametrize("stage", ["G3-R4", "G3-R4-C1", "G3-R4-C2", "G3-R4-C3"])
def test_corrective_boundary_retains_predecessor_and_versioned_full_inventory(stage):
    coverage, inventory, manifest = documents()
    manifest["session_boundary"]["stage"] = stage
    manifest["session_boundary"]["prior_receipt_sha256"] = ""
    with pytest.raises(ValueError, match="predecessor"):
        validate(coverage, inventory, manifest)


def test_current_versioned_inventory_retains_original_gate_and_every_requirement():
    _, inventory, manifest = documents()
    path = manifest["staged_execution"]["coverage_matrix"]
    coverage = json.loads((ROOT / DIRECTORY / path).read_text(encoding="utf-8"))
    validate(coverage, inventory, manifest)
    assert coverage["g3_closure_eligible"] is False
    assert len(coverage["requirements"]) == 35
    assert len(coverage["legacy_requirements"]) == 167
    assert len(coverage["packages"]) == 14


@pytest.mark.parametrize(
    "key",
    ["requirements", "legacy_requirements", "packages", "legacy_sources", "historical_obligations"],
)
def test_omitted_inventory_blocks_qualification(key):
    coverage, inventory, manifest = documents()
    coverage[key].pop()
    with pytest.raises(ValueError, match="inventory"):
        validate(coverage, inventory, manifest)


@pytest.mark.parametrize(
    "fault", ["duplicate", "criterion", "closure", "gate", "acceptance", "receipt", "source_hash"]
)
def test_unqualified_evidence_cannot_become_closure(fault):
    coverage, inventory, manifest = documents()
    if fault == "duplicate":
        coverage["requirements"].append(copy.deepcopy(coverage["requirements"][0]))
    if fault == "criterion":
        coverage["packages"][0]["original_criteria"]["verification"] = "CI is enough"
    if fault == "closure":
        coverage["g3_closure_eligible"] = True
    if fault == "gate":
        manifest["gates"]["G3"] = "passed"
    if fault == "acceptance":
        coverage["requirements"][0]["formal_acceptance"] = True
    if fault == "receipt":
        manifest["session_boundary"]["prior_receipt_sha256"] = ""
    if fault == "source_hash":
        coverage["legacy_sources"][0]["evidence"][0]["source_sha256_utf8_lf"] = "0" * 64
    with pytest.raises(ValueError):
        validate(coverage, inventory, manifest)
