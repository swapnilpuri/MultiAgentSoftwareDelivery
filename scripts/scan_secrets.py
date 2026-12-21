"""Scan Git-visible source; only known manifest hash fields are nonsecret metadata."""

import re
import subprocess
from pathlib import Path

from detect_secrets.core.secrets_collection import SecretsCollection
from detect_secrets.settings import default_settings

from scripts.execution_guard import (
    AUTHORITY_HASH,
    BASES,
    LOCAL_ORCHESTRATOR_ROOT,
    ORCHESTRATOR_AUTHORITY_HASH,
    ORCHESTRATOR_PUBLICATION_HEAD,
    QUARANTINE,
)


def reviewed_hash_metadata(name: str, line: str, finding_type: str) -> bool:
    """Only hash-shaped fields in specific provenance records are nonsecret."""
    if finding_type != "Hex High Entropy String":
        return False
    path = Path(name).as_posix()
    fields = {
        "docs/governance/STANDARDS_MANIFEST.yaml": r"(?:source|imported)_sha256",
        "docs/04-ui-ux/approved-v5.0/BASELINE-INTEGRITY.json": r"(?:baseline_|current_)?sha256",
        "docs/autonomous-execution/approved-baseline-v1.0.6.json": (
            r"sha256_utf8_lf|original_attachment_sha256|tree_sha256|approved_commit|commit|approved_local_root|initial_commit"
        ),
        "docs/autonomous-execution/requirements-inventory.json": (
            r"sha256_utf8_lf|original_attachment_sha256|commit"
        ),
        "docs/autonomous-execution/execution-manifest.json": (
            r"requirements_inventory_sha256_utf8_lf|commit|candidate_commit|prior_receipt_sha256"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v1.json": r"source_sha256_utf8_lf",
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v2.json": r"source_sha256_utf8_lf",
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v3.json": r"source_sha256_utf8_lf",
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v4.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v5.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v6.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v7.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v8.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v9.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v10.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v11.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v12.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v13.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
        "docs/autonomous-execution/G3_REQUIREMENTS_COVERAGE_v14.json": (
            r"source_sha256_utf8_lf|c3_predecessor_receipt_sha256|c3_agent_commit|commit"
        ),
    }
    if path in fields and re.fullmatch(
        r'\s*"(?:' + fields[path] + r')": "(?:[a-f0-9]{64}|[a-f0-9]{40})",?', line
    ):
        return True
    if path == "scripts/execution_guard.py":
        constants = {
            AUTHORITY_HASH,
            QUARANTINE,
            LOCAL_ORCHESTRATOR_ROOT,
            ORCHESTRATOR_AUTHORITY_HASH,
            ORCHESTRATOR_PUBLICATION_HEAD,
            *(sha for _, sha in BASES.values()),
        }
        return any('"' + digest + '"' in line for digest in constants) and bool(
            re.fullmatch(
                r"(?:AUTHORITY_HASH|QUARANTINE|LOCAL_ORCHESTRATOR_ROOT|ORCHESTRATOR_AUTHORITY_HASH|"
                r'ORCHESTRATOR_PUBLICATION_HEAD) = "[a-f0-9]+"|'
                r'    "[a-z-]+": \("[A-Za-z-]+", "[a-f0-9]+"\),',
                line,
            )
        )
    return False


def within_repository(root: Path, name: str) -> bool:
    return (root / name).resolve().is_relative_to(root.resolve())


def main() -> int:
    names = (
        subprocess.check_output(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"]
        )
        .decode()
        .split("\0")
    )
    secrets = SecretsCollection()
    count = 0
    with default_settings():
        for name in sorted(set(names) - {""}):
            if not within_repository(Path.cwd(), name):
                print("Refusing to scan a path outside the repository")
                count += 1
                continue
            if Path(name).is_file():
                secrets.scan_file(name)
    for name, findings in secrets.data.items():
        lines = Path(name).read_text(encoding="utf-8", errors="replace").splitlines()
        for finding in findings:
            is_manifest_hash = reviewed_hash_metadata(
                name,
                lines[finding.line_number - 1] if 0 < finding.line_number <= len(lines) else "",
                finding.type,
            )
            if not is_manifest_hash:
                print(f"Potential secret: {name}:{finding.line_number} ({finding.type})")
                count += 1
    print(f"Secret scan: {count} findings")
    return int(bool(count))


if __name__ == "__main__":
    raise SystemExit(main())
