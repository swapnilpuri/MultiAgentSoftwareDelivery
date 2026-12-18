"""Reject missing G3 inventory and closure based on partial or simulated evidence."""

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = Path("docs/autonomous-execution")


def validate(coverage: dict[str, Any], inventory: dict[str, Any], manifest: dict[str, Any]) -> None:
    if coverage.get("baseline_id") != manifest["baseline_id"]:
        raise ValueError("Coverage belongs to another baseline")
    boundary = manifest.get("session_boundary", {})
    if re.fullmatch(r"G3-R4(?:-C[1-9][0-9]*)?", boundary.get("stage", "")) and not re.fullmatch(
        r"[a-f0-9]{64}", boundary.get("prior_receipt_sha256", "")
    ):
        raise ValueError("G3 corrective stages must preserve their predecessor receipt binding")
    for key, expected in (
        ("requirements", {row["Requirement ID"] for row in inventory["fpa_requirements"]}),
        ("legacy_requirements", {row["id"] for row in inventory["declared_legacy_ids"]}),
        ("packages", {row["id"] for row in manifest["packages"]}),
        ("legacy_sources", {row["path"] for row in inventory["legacy_sources"]}),
        ("historical_obligations", {row["id"] for row in manifest["obligations"]}),
    ):
        rows = coverage.get(key, [])
        actual = [row["id"] for row in rows]
        if len(actual) != len(set(actual)) or set(actual) != expected:
            raise ValueError("Incomplete or duplicate coverage inventory: " + key)
        for row in rows:
            if (
                row.get("status") not in {"verified", "partial", "unverified", "retained_open"}
                or not row.get("evidence")
                or not row.get("limitations")
                or row.get("formal_acceptance") is not False
            ):
                raise ValueError("Coverage requires evidence, limitations and separate acceptance")
    package_rows = {row["id"]: row for row in coverage["packages"]}
    source_rows = {row["id"]: row for row in coverage["legacy_sources"]}
    for source in inventory["legacy_sources"]:
        if source_rows[source["path"]]["evidence"] != [
            {
                "source_sha256_utf8_lf": source["sha256_utf8_lf"],
                "coverage": source["coverage"],
            }
        ]:
            raise ValueError("A normative source provenance binding was changed")
    for package in manifest["packages"]:
        if package_rows[package["id"]].get("original_criteria") != {
            key: package[key]
            for key in ("verification", "security", "migration", "deliverable", "requirements")
        }:
            raise ValueError("An original package criterion was changed or omitted")
    expected_g3 = {
        "all_remaining_approved_functional_requirements",
        "frontend_implementation",
        "backend_implementation",
        "agent_orchestration",
        "coding_agent_execution",
        "cross_service_integration",
        "durable_execution_and_recovery",
        "human_intervention",
        "acceptance_workflows",
    }
    criteria = coverage.get("g3_exit_criteria", [])
    if len(criteria) != len(expected_g3) or {row["id"] for row in criteria} != expected_g3:
        raise ValueError("Every original mandatory G3 criterion must be retained")
    if any(
        row.get("status") not in {"verified", "partial", "unverified"}
        or not row.get("evidence")
        or not row.get("remaining")
        for row in criteria
    ):
        raise ValueError("G3 criteria need actual evidence and an explicit remaining disposition")
    eligible = all(row["status"] == "verified" for row in criteria) and all(
        row["status"] == "verified"
        for key in ("requirements", "legacy_requirements", "packages", "legacy_sources")
        for row in coverage[key]
    )
    if coverage.get("g3_closure_eligible") is not eligible:
        raise ValueError("Partial or unverified coverage cannot establish G3 closure")
    if not eligible and (
        manifest["gates"]["G3"] != "in_progress"
        or not coverage.get("next_corrective_stage", "").startswith("G3-")
    ):
        raise ValueError("Unresolved mandatory G3 work cannot move to G4")


def main() -> None:
    def read(name: str) -> dict[str, Any]:
        value = json.loads((ROOT / DIRECTORY / name).read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise ValueError("Expected a coverage document object")
        return value

    manifest = read("execution-manifest.json")
    inventory = read("requirements-inventory.json")
    validate(read("G3_REQUIREMENTS_COVERAGE_v1.json"), inventory, manifest)
    latest = manifest.get("staged_execution", {}).get(
        "coverage_matrix", "G3_REQUIREMENTS_COVERAGE_v1.json"
    )
    if not re.fullmatch(r"G3_REQUIREMENTS_COVERAGE_v[1-9][0-9]*\.json", latest):
        raise ValueError("Coverage must reference a versioned canonical inventory")
    if latest != "G3_REQUIREMENTS_COVERAGE_v1.json":
        validate(read(latest), inventory, manifest)
    print("Complete G3 coverage inventory: PASS; engineering closure remains evidence-dependent")


if __name__ == "__main__":
    main()
