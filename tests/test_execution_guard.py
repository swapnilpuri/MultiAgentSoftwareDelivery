"""Recovery failures must deny actions without modifying any candidate repository."""

import copy
import json
import shutil
import subprocess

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


@pytest.fixture
def action_workspace(tmp_path, monkeypatch, documents):
    """Native Git checks run against a disposable workspace on both CI and Windows."""
    root = tmp_path / "fpae-v106-central"
    root.mkdir()
    branch = "docs/fpae-v106-baseline"
    subprocess.run(["git", "init", "-b", branch, str(root)], check=True, capture_output=True)
    (root / "source.txt").write_text("prepared source\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(root), "add", "source.txt"], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "-c",
            "user.name=Recovery gate fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "commit",
            "-m",
            "fixture",
        ],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "remote",
            "add",
            "origin",
            "https://github.com/swapnilpuri/MultiAgentSoftwareDelivery.git",
        ],
        check=True,
    )
    baseline = documents[0]
    row = next(row for row in baseline["repositories"] if row["id"] == "central")
    row["approved_commit"] = guard.git(root, "rev-parse", "HEAD")
    # Source validation is tested independently above and by the mandatory CI gate.
    # Only the native workspace adapter uses this synthetic authority fixture.
    monkeypatch.setattr(guard, "verify_checkpoint", lambda _: baseline)
    return root


def test_native_git_identity_matches_declared_scope(action_workspace):
    result = guard.verify_action("central", "inspect", root=action_workspace)
    assert result["repository"] == "swapnilpuri/MultiAgentSoftwareDelivery"


@pytest.fixture
def preparation_worktree(action_workspace):
    prepared = action_workspace.parent / (action_workspace.name + "-qa")
    guard.git(
        action_workspace, "worktree", "add", "-b", "feat/fpae-v106-qa-readiness", str(prepared)
    )
    return action_workspace, prepared, guard.git(prepared, "rev-parse", "HEAD")


def test_registered_preparation_uses_exact_canonical_repository_and_does_not_change_it(
    preparation_worktree,
):
    root, prepared, head = preparation_worktree
    before = guard.git(root, "status", "--porcelain")
    result = guard.verify_action(
        "central", "edit", expected_head=head, root=root, preparation_worktree=prepared
    )
    assert result["preparation_only"] == "true" and result["canonical_head"] == head
    assert guard.git(root, "rev-parse", "HEAD") == head
    assert guard.git(root, "status", "--porcelain") == before


@pytest.mark.parametrize(
    "action", ["local_commit", "feature_publish", "draft_pr", "merge", "deploy"]
)
def test_preparation_cannot_commit_publish_or_invoke_protected_actions(
    preparation_worktree, action
):
    root, prepared, head = preparation_worktree
    with pytest.raises(guard.BaselineRejected):
        guard.verify_action(
            "central", action, expected_head=head, root=root, preparation_worktree=prepared
        )


def test_unregistered_clone_with_the_same_origin_and_commit_is_not_preparation_authority(
    preparation_worktree,
):
    root, prepared, head = preparation_worktree
    clone = root.parent / (root.name + "-lookalike")
    guard.git(root, "clone", "--local", str(prepared), str(clone))
    guard.git(
        clone,
        "remote",
        "set-url",
        "origin",
        guard.git(root, "config", "--get", "remote.origin.url"),
    )
    with pytest.raises(guard.BaselineRejected, match="registered isolated"):
        guard.verify_action(
            "central", "edit", expected_head=head, root=root, preparation_worktree=clone
        )


def test_preparation_cannot_use_a_stale_head_or_protected_branch(preparation_worktree):
    root, prepared, head = preparation_worktree
    with pytest.raises(guard.BaselineRejected, match="Source changed"):
        guard.verify_action(
            "central", "test", expected_head="0" * 40, root=root, preparation_worktree=prepared
        )
    guard.git(prepared, "checkout", "-b", "main")
    with pytest.raises(guard.BaselineRejected, match="registered isolated"):
        guard.verify_action(
            "central", "edit", expected_head=head, root=root, preparation_worktree=prepared
        )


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


def test_exact_head_prevents_action_after_source_change(action_workspace):
    with pytest.raises(guard.BaselineRejected, match="Source changed"):
        guard.verify_action("central", "edit", expected_head="0" * 40, root=action_workspace)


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


def test_uncommitted_publication_is_denied_without_remote_action(action_workspace):
    with pytest.raises(guard.BaselineRejected, match="clean committed head"):
        guard.verify_action("central", "feature_publish", root=action_workspace)


@pytest.mark.parametrize("changed", ["branch", "remote"])
def test_substituted_git_identity_is_denied(action_workspace, changed):
    if changed == "branch":
        guard.git(action_workspace, "checkout", "-b", "historical-candidate")
    else:
        guard.git(action_workspace, "remote", "set-url", "origin", "https://example.invalid/other")
    with pytest.raises(guard.BaselineRejected):
        guard.verify_action("central", "edit", root=action_workspace)


def test_clean_local_orchestrator_cannot_gain_publication_authority(documents):
    with pytest.raises(guard.BaselineRejected, match="Only the new independent local"):
        guard.verify_local_orchestrator(documents[0], "feature_publish", None, guard.ROOT)


def test_independent_root_and_remote_are_enforced(action_workspace, documents, monkeypatch):
    checkout = action_workspace.parent / "fpae-v106-orchestrator"
    action_workspace.rename(checkout)
    guard.git(checkout, "remote", "remove", "origin")
    guard.git(checkout, "checkout", "-b", "feat/fpae-v106-foundation")
    head = guard.git(checkout, "rev-parse", "HEAD")
    monkeypatch.setattr(guard, "LOCAL_ORCHESTRATOR_ROOT", head)
    baseline = documents[0]
    baseline["clean_orchestrator"]["approved_local_root"] = head
    result = guard.verify_local_orchestrator(baseline, "edit", head, action_workspace)
    assert result["repository"] == "local-only/masd-orchestrator"
    guard.git(checkout, "remote", "add", "origin", "https://example.invalid/remote")
    with pytest.raises(guard.BaselineRejected, match="provenance or isolation"):
        guard.verify_local_orchestrator(baseline, "edit", head, action_workspace)


@pytest.fixture
def authorized_orchestrator(action_workspace, documents, monkeypatch):
    checkout = action_workspace.parent / "fpae-v106-orchestrator"
    action_workspace.rename(checkout)
    guard.git(checkout, "remote", "remove", "origin")
    guard.git(checkout, "checkout", "-b", "feat/fpae-v106-foundation")
    head = guard.git(checkout, "rev-parse", "HEAD")
    monkeypatch.setattr(guard, "LOCAL_ORCHESTRATOR_ROOT", head)
    monkeypatch.setattr(guard, "ORCHESTRATOR_PUBLICATION_HEAD", head)
    baseline = documents[0]
    baseline["clean_orchestrator"]["approved_local_root"] = head
    baseline["orchestrator_repository_authorization"]["initial_commit"] = head
    return checkout, baseline, head, action_workspace


def test_scoped_owner_authority_allows_only_exact_initial_clean_creation(authorized_orchestrator):
    checkout, baseline, head, root = authorized_orchestrator
    result = guard.verify_local_orchestrator(baseline, "repository_create", head, root)
    assert result["repository"] == "swapnilpuri/masd-orchestrator-runtime"
    (checkout / "unreviewed.txt").write_text("Uncommitted source", encoding="utf-8")
    with pytest.raises(guard.BaselineRejected, match="clean committed"):
        guard.verify_local_orchestrator(baseline, "repository_create", head, root)


def test_private_origin_is_required_before_controlled_publication(
    authorized_orchestrator, monkeypatch
):
    checkout, baseline, head, root = authorized_orchestrator
    with pytest.raises(guard.BaselineRejected, match="private origin"):
        guard.verify_local_orchestrator(baseline, "feature_publish", head, root)
    guard.git(
        checkout, "remote", "add", "origin", "https://github.com/" + guard.ORCHESTRATOR_REPOSITORY
    )
    observed = []
    monkeypatch.setattr(guard, "ensure_private_orchestrator", lambda: observed.append(True))
    result = guard.verify_local_orchestrator(baseline, "feature_publish", head, root)
    assert result["head"] == head and observed == [True]
    guard.git(
        checkout, "remote", "set-url", "origin", "https://github.com/swapnilpuri/masd-orchestrator"
    )
    with pytest.raises(guard.BaselineRejected, match="unauthorized remote"):
        guard.verify_local_orchestrator(baseline, "feature_publish", head, root)


@pytest.mark.parametrize("action", ["merge", "deploy", "release"])
def test_scoped_publication_never_authorizes_protected_actions(authorized_orchestrator, action):
    _, baseline, head, root = authorized_orchestrator
    with pytest.raises(guard.BaselineRejected):
        guard.verify_local_orchestrator(baseline, action, head, root)


def test_public_orchestrator_target_is_denied(monkeypatch):
    from types import SimpleNamespace

    monkeypatch.setattr(guard.subprocess, "run", lambda *a, **k: SimpleNamespace(stdout="false"))
    with pytest.raises(guard.BaselineRejected, match="remain private"):
        guard.ensure_private_orchestrator()


def test_new_owner_record_cannot_substitute_repository_or_candidate(documents):
    documents[0]["orchestrator_repository_authorization"]["repository"] = (
        "swapnilpuri/masd-orchestrator"
    )
    with pytest.raises(guard.BaselineRejected, match="publication authority"):
        guard.validate_documents(*documents)
