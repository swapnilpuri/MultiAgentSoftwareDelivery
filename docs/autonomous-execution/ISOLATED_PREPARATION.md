# Isolated engineering preparation

Use a registered worktree of the existing approved repository while its canonical
candidate is frozen under verification. This is local preparation, not another
repository or an authoritative implementation baseline.

The optional `execution_guard.py --preparation-worktree ABSOLUTE_PATH` applies only
to inspect/edit/test with an exact expected head. It checks canonical repository,
origin and branch, registered worktree membership, shared Git common directory,
direct workspace/prefix boundaries, local feature branch, approved-main lineage
and canonical-head ancestry. Same-origin independent clones do not qualify.
The separately authorized private Orchestrator is excluded from this extension.

Commit/publication/protected actions are denied in preparation. Reconcile the
specific changes into the canonical approved implementation branch after the
reader releases it; preserve the preparation and qualify the resulting exact
candidate through all mandatory checks. A new canonical head stales preparation
until it incorporates that lineage. No existing quarantine, merge, deployment,
financial or product-acceptance condition changes.

Native disposable Git validation:50 guard checks passed after this extension,
including unchanged canonical identity, positive exact preparation, local commit/
publication/protected refusals, same-origin clone refusal, stale head and protected
branch refusal. Actual Source QA preparation returned preparation_only=true.
