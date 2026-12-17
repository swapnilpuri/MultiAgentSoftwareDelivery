"""Operational v1.0.6 baseline gate; separate from client-project execution authority."""

import argparse
import hashlib
import json
import subprocess
from graphlib import TopologicalSorter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = Path("docs/autonomous-execution")
AUTHORITY_HASH = "9664e68312f405e849c1ff4d87af988daf897ca382c9bbef8f8b2dc93d2a8786"
QUARANTINE = "c68f207198830b4faf32a0f4089cd68df35bf251"
LOCAL_ORCHESTRATOR_ROOT = "d4585e9a93d0fe063fb9e36e12fffd37013aa093"
ORCHESTRATOR_PUBLICATION_HEAD = "805d04ea34971e6e1e44b763c5c6748392d8dc38"
ORCHESTRATOR_AUTHORITY_HASH = "f7308733d480d5db8ce069ac7ac9712e937152dfce286afda4c8d8d0fb4d62ca"
ORCHESTRATOR_REPOSITORY = "swapnilpuri/masd-orchestrator-runtime"
BASES = {
    "central": ("MultiAgentSoftwareDelivery", "04a36099d394434c3cf86dfd5f5c8f86186cec65"),
    "contracts": ("masd-contracts", "216b837307bedd61803a6037e925525052b8702f"),
    "project-service": ("masd-project-service", "b250329a9bf09ed702a26d6d9f415a92214d6b29"),
    "web": ("masd-web", "9b450dba85291a2156e7da3d24b38fc92635703e"),
    "agent-service": ("masd-agent-service", "82754808dbc9106c78fef5475316bce8d48086cd"),
    "llm-gateway": ("masd-llm-gateway", "4704e394eaf16a5b784df9d8a2f497c9f8960ba0"),
    "infrastructure": ("masd-infrastructure", "e2436ef55edcda0c03dd2354ddff6250934b1671"),
}
LOCAL_ACTIONS = {"inspect", "edit", "test", "local_commit"}
EXTERNAL_ACTIONS = {"feature_publish", "draft_pr"}


class BaselineRejected(ValueError):
    """An affected action must not proceed under this checkpoint."""


def text_hash(path: Path) -> str:
    return hashlib.sha256(path.read_text(encoding="utf-8").encode()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise BaselineRejected("A versioned baseline object is required")
    return value


def validate_documents(
    baseline: dict[str, Any], manifest: dict[str, Any], inventory: dict[str, Any]
) -> None:
    if (
        baseline.get("schema_version") != "2.0.0"
        or manifest.get("schema_version") != "2.0.0"
        or baseline.get("baseline_id") != "MASD-v1.0.6-2026-12-14"
        or manifest.get("baseline_id") != baseline["baseline_id"]
        or inventory.get("baseline_id") != baseline["baseline_id"]
        or baseline.get("revision") != manifest.get("baseline_revision")
        or baseline.get("owner_authority", {}).get("id") != "recovery-v1.0.6"
        or baseline["owner_authority"].get("sha256_utf8_lf") != AUTHORITY_HASH
        or manifest.get("authority_id") != "recovery-v1.0.6"
        or manifest.get("historical_progress_imported") is not False
        or manifest.get("runtime_dispatch_enabled") is not False
        or manifest.get("product_execution_authority_issued") is not False
        or manifest.get("external_orchestrator_publication_allowed") is not False
    ):
        raise BaselineRejected("Stale, unverified or mismatched execution authority")
    rows = baseline.get("repositories", [])
    actual = {row["id"]: (row["repository"], row["approved_commit"]) for row in rows}
    expected = {role: ("swapnilpuri/" + repo, sha) for role, (repo, sha) in BASES.items()}
    if actual != expected or len(rows) != len(expected):
        raise BaselineRejected(
            "Repository inventory differs from the exact owner-approved baseline"
        )
    if not any(
        source.get("id") == "recovery-v1.0.6"
        and source.get("path") == "docs/autonomous-execution/authority/recovery-v1.0.6.md"
        and source.get("sha256_utf8_lf") == AUTHORITY_HASH
        for source in baseline.get("authority_sources", [])
    ):
        raise BaselineRejected("Current owner authority must be retained and verified")
    for row in rows:
        directory = "fpae-v106-" + ("gateway" if row["id"] == "llm-gateway" else row["id"])
        if row.get("local_directory") != directory or row.get("approved_branch") != "main":
            raise BaselineRejected("An approved checkout identity was substituted")
    scoped = baseline.get("orchestrator_repository_authorization")
    if scoped is not None and (
        scoped
        != {
            "repository": ORCHESTRATOR_REPOSITORY,
            "private": True,
            "initial_commit": ORCHESTRATOR_PUBLICATION_HEAD,
            "branch": "feat/fpae-v106-foundation",
            "authority_id": "orchestrator-repository-authorization-2026-12-15",
        }
        or not any(
            source.get("id") == scoped["authority_id"]
            and source.get("path")
            == (
                "docs/autonomous-execution/authority/"
                "orchestrator-repository-authorization-2026-12-15.md"
            )
            and source.get("sha256_utf8_lf") == ORCHESTRATOR_AUTHORITY_HASH
            for source in baseline.get("authority_sources", [])
        )
    ):
        raise BaselineRejected("The explicit Orchestrator publication authority changed")
    if any(value is not False for value in baseline.get("restrictions", {}).values()) or set(
        baseline.get("restrictions", {})
    ) != {
        "paid_provider_calls",
        "remote_repository_creation",
        "quarantined_repository_publication",
        "automatic_merge",
        "production_deployment",
        "protected_identity_or_data_mutation",
    }:
        raise BaselineRejected("A protected-action restriction is missing or weakened")
    quarantines = baseline.get("quarantine", [])
    if (
        len(quarantines) != 1
        or quarantines[0].get("commit") != QUARANTINE
        or quarantines[0].get("repository") != "swapnilpuri/masd-orchestrator"
        or quarantines[0].get("branch") != "feat/temporal-workflow-foundation"
        or set(quarantines[0].get("actions_forbidden", []))
        != {"push", "merge", "delete", "repurpose", "implementation_parent"}
    ):
        raise BaselineRejected("The owner-mandated quarantine is missing")
    packages = manifest.get("packages", [])
    graph = {p["id"]: p["dependencies"] for p in packages}
    if (
        len(graph) != 14
        or len(packages) != 14
        or any(not set(deps) <= graph.keys() for deps in graph.values())
    ):
        raise BaselineRejected("Incomplete canonical dependency inventory")
    try:
        tuple(TopologicalSorter(graph).static_order())
    except ValueError as exc:
        raise BaselineRejected("Execution dependencies contain a cycle") from exc
    fpa_ids = {row["Requirement ID"] for row in inventory.get("fpa_requirements", [])}
    mapped = {ident for p in packages for ident in p["requirements"]}
    if fpa_ids != {f"FPA-REQ-{i:03}" for i in range(1, 36)} or mapped != fpa_ids:
        raise BaselineRejected("Canonical FPA requirements are missing or unmapped")
    if not inventory.get("legacy_sources") or not inventory.get("declared_legacy_ids"):
        raise BaselineRejected("The broader approved requirements inventory is missing")
    legacy = {source["path"] for source in inventory["legacy_sources"]}
    if len(inventory.get("obligation_sources", [])) != 3 or any(
        set(package.get("legacy_requirement_sources", [])) != legacy for package in packages
    ):
        raise BaselineRejected("Legacy requirements and obligations must remain mapped")
    if len(manifest.get("obligations", [])) < 16:
        raise BaselineRejected("Historical obligations must remain explicit")
    for package in packages:
        if package.get("completion_credit") is not False:
            raise BaselineRejected("Historical candidate completion cannot be imported implicitly")


def verify_checkpoint(root: Path = ROOT) -> dict[str, Any]:
    baseline = read_json(root / DIRECTORY / "approved-baseline-v1.0.6.json")
    manifest = read_json(root / DIRECTORY / "execution-manifest.json")
    inventory = read_json(root / DIRECTORY / "requirements-inventory.json")
    validate_documents(baseline, manifest, inventory)
    paths = [
        *baseline["authority_sources"],
        *inventory["legacy_sources"],
        *inventory["obligation_sources"],
        *baseline["reconciliation_inputs"],
    ]
    for source in paths:
        path = (root / source.get("path", source.get("snapshot", ""))).resolve(strict=True)
        if not path.is_relative_to(root.resolve()) or text_hash(path) != source["sha256_utf8_lf"]:
            raise BaselineRejected("An approved authority or normative source changed")
    if text_hash(root / DIRECTORY / "requirements-inventory.json") != manifest.get(
        "requirements_inventory_sha256_utf8_lf"
    ):
        raise BaselineRejected("The requirement inventory differs from the retained checkpoint")
    source_root = root / baseline["design"]["source_directory"]
    files = sorted(
        (p for p in source_root.rglob("*") if p.is_file()),
        key=lambda p: p.relative_to(source_root).as_posix(),
    )
    listing = "".join(
        hashlib.sha256(p.read_bytes()).hexdigest()
        + "  "
        + p.relative_to(source_root).as_posix()
        + "\n"
        for p in files
    )
    if (
        len(files) != baseline["design"]["file_count"]
        or hashlib.sha256(listing.encode()).hexdigest() != baseline["design"]["tree_sha256"]
    ):
        raise BaselineRejected("The approved design source identity changed")
    return baseline


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(root), *args],
        check=True,
        capture_output=True,
        text=True,
        timeout=10,
    )
    return result.stdout.strip()


def verify_action(
    role: str,
    action: str,
    *,
    expected_head: str | None = None,
    root: Path = ROOT,
    preparation_worktree: Path | None = None,
) -> dict[str, str]:
    baseline = verify_checkpoint(root)
    if role == "local-orchestrator":
        if preparation_worktree is not None:
            raise BaselineRejected("Orchestrator worktree authority is separately scoped")
        return verify_local_orchestrator(baseline, action, expected_head, root)
    if role not in BASES or action not in LOCAL_ACTIONS | EXTERNAL_ACTIONS:
        raise BaselineRejected("This operation/repository needs separate valid authority")
    row = next(row for row in baseline["repositories"] if row["id"] == role)
    checkout = (root.parent / row["local_directory"]).resolve(strict=True)
    if checkout.parent != root.parent.resolve() or not checkout.name.startswith("fpae-v106-"):
        raise BaselineRejected("Only the clean authorized worktree can be used")
    if Path(git(checkout, "rev-parse", "--show-toplevel")).resolve() != checkout:
        raise BaselineRejected("The checkout identity differs from the declared workspace")
    origin = git(checkout, "config", "--get", "remote.origin.url").removesuffix(".git")
    if origin.lower() != ("https://github.com/" + row["repository"]).lower():
        raise BaselineRejected("The Git remote differs from the approved repository")
    if git(checkout, "branch", "--show-current") != row["implementation_branch"]:
        raise BaselineRejected("The current branch is not the authorized implementation branch")
    canonical_head = git(checkout, "rev-parse", "HEAD")
    if preparation_worktree is not None:
        if action not in {"inspect", "edit", "test"} or expected_head is None:
            raise BaselineRejected("Preparation worktrees cannot commit or publish candidates")
        prepared = preparation_worktree.absolute()
        resolved = prepared.resolve(strict=True)
        listed = {
            Path(item.removeprefix("worktree ")).resolve()
            for item in git(checkout, "worktree", "list", "--porcelain", "-z").split("\0")
            if item.startswith("worktree ")
        }
        if (
            resolved != prepared
            or resolved.parent != root.parent.resolve()
            or not resolved.name.startswith(checkout.name + "-")
            or resolved not in listed
            or Path(git(resolved, "rev-parse", "--show-toplevel")).resolve() != resolved
            or git(resolved, "rev-parse", "--path-format=absolute", "--git-common-dir")
            != git(checkout, "rev-parse", "--path-format=absolute", "--git-common-dir")
            or not git(resolved, "branch", "--show-current").startswith("feat/fpae-v106-")
        ):
            raise BaselineRejected(
                "Preparation must use a registered isolated worktree of this repository"
            )
        git(resolved, "merge-base", "--is-ancestor", canonical_head, "HEAD")
        checkout = resolved
    head = git(checkout, "rev-parse", "HEAD")
    if expected_head is not None and expected_head != head:
        raise BaselineRejected("Source changed after the action was prepared")
    git(checkout, "merge-base", "--is-ancestor", row["approved_commit"], head)
    if action in EXTERNAL_ACTIONS:
        if expected_head is None or git(checkout, "status", "--porcelain"):
            raise BaselineRejected("Publication requires the exact prepared clean committed head")
        remote = subprocess.run(
            ["gh", "api", "repos/" + row["repository"] + "/commits/main", "--jq", ".sha"],
            check=True,
            capture_output=True,
            text=True,
            timeout=15,
        ).stdout.strip()
        if remote != row["approved_commit"]:
            raise BaselineRejected(
                "Remote main changed; reconcile rather than substituting a baseline"
            )
    result = {
        "baseline_id": baseline["baseline_id"],
        "repository": row["repository"],
        "head": head,
        "action": action,
        "authority": "recovery-v1.0.6",
    }
    if preparation_worktree is not None:
        result.update(
            preparation_only="true", worktree=str(checkout), canonical_head=canonical_head
        )
    return result


def verify_local_orchestrator(
    baseline: dict[str, Any], action: str, expected_head: str | None, root: Path
) -> dict[str, str]:
    """Retain the clean root and enforce the owner's separate private-target exception."""
    row = baseline["clean_orchestrator"]
    scoped = baseline.get("orchestrator_repository_authorization")
    publication_actions = EXTERNAL_ACTIONS | {"repository_create", "configure_remote"}
    if (
        action not in LOCAL_ACTIONS | publication_actions
        or (action in publication_actions and (not scoped or expected_head is None))
        or row.get("approved_local_root") != LOCAL_ORCHESTRATOR_ROOT
        or row.get("local_directory") != "fpae-v106-orchestrator"
        or row.get("implementation_branch") != "feat/fpae-v106-foundation"
        or row.get("remote_publication") is not False
        or row.get("historical_parent_permitted") is not False
    ):
        raise BaselineRejected("Only the new independent local Orchestrator is authorized")
    checkout = (root.parent / row["local_directory"]).resolve(strict=True)
    if (
        checkout.parent != root.parent.resolve()
        or Path(git(checkout, "rev-parse", "--show-toplevel")).resolve() != checkout
        or git(checkout, "branch", "--show-current") != row["implementation_branch"]
        or git(checkout, "rev-list", "--max-parents=0", "HEAD") != LOCAL_ORCHESTRATOR_ROOT
    ):
        raise BaselineRejected("Local-only Orchestrator provenance or isolation changed")
    head = git(checkout, "rev-parse", "HEAD")
    if expected_head is not None and expected_head != head:
        raise BaselineRejected("Source changed after the action was prepared")
    remotes = git(checkout, "remote").splitlines()
    if remotes or action in publication_actions:
        if not scoped or scoped.get("repository") != ORCHESTRATOR_REPOSITORY:
            raise BaselineRejected("Local-only Orchestrator provenance or isolation changed")
        if remotes and (
            remotes != ["origin"]
            or git(checkout, "config", "--get", "remote.origin.url").removesuffix(".git")
            != "https://github.com/" + ORCHESTRATOR_REPOSITORY
        ):
            raise BaselineRejected(
                "Orchestrator provenance or isolation changed: unauthorized remote"
            )
        git(checkout, "merge-base", "--is-ancestor", ORCHESTRATOR_PUBLICATION_HEAD, head)
        if action in publication_actions:
            if expected_head is None or git(checkout, "status", "--porcelain"):
                raise BaselineRejected(
                    "Publication requires the exact prepared clean committed head"
                )
            if not remotes and head != ORCHESTRATOR_PUBLICATION_HEAD:
                raise BaselineRejected(
                    "Initial publication must use the exact owner-authorized head"
                )
            if action in EXTERNAL_ACTIONS and remotes != ["origin"]:
                raise BaselineRejected("An explicitly authorized private origin is required")
            if action != "repository_create":
                ensure_private_orchestrator()
        return {
            "baseline_id": baseline["baseline_id"],
            "repository": ORCHESTRATOR_REPOSITORY,
            "head": head,
            "action": action,
            "authority": scoped["authority_id"],
        }
    return {
        "baseline_id": baseline["baseline_id"],
        "repository": "local-only/masd-orchestrator",
        "head": head,
        "action": action,
        "authority": "recovery-v1.0.6-clean-local-baseline",
    }


def ensure_private_orchestrator() -> None:
    private = subprocess.run(
        ["gh", "api", "repos/" + ORCHESTRATOR_REPOSITORY, "--jq", ".private"],
        check=True,
        capture_output=True,
        text=True,
        timeout=15,
    ).stdout.strip()
    if private != "true":
        raise BaselineRejected("The authorized Orchestrator repository must remain private")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", choices=(*BASES, "local-orchestrator"))
    parser.add_argument("--action", default="inspect")
    parser.add_argument("--expected-head")
    parser.add_argument("--preparation-worktree", type=Path)
    args = parser.parse_args()
    try:
        value = (
            verify_action(
                args.role,
                args.action,
                expected_head=args.expected_head,
                preparation_worktree=args.preparation_worktree,
            )
            if args.role
            else {"baseline_id": verify_checkpoint()["baseline_id"]}
        )
    except (BaselineRejected, OSError, ValueError, KeyError, subprocess.SubprocessError):
        raise SystemExit(
            "Baseline gate DENIED: reconcile current owner authority and source"
        ) from None
    print(json.dumps(value, sort_keys=True))


if __name__ == "__main__":
    main()
