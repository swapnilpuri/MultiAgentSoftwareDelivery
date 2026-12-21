# MASD — Final G1 Design and Architecture Authorization v1.0.4

Continue under the previously submitted:

- Master Full-Project Autonomous Engineering Execution Prompt v1.0.
- G1 Activation Overlay v1.0.1.
- Existing G1 checkpoint and execution manifest at local commit a654670.

Do not restart completed G1 preparation.

## 1. R1.2b closure

Acknowledge the independently verified conditional closure of R1.2b.

All four merged baselines, mandatory post-merge CI workflows and Project Service OpenAPI 0.17.0 copies have been independently verified.

Preserve all accepted functionality, historical evidence, acceptance criteria and outstanding obligations.

## 2. Consolidated v5.0 design acceptance

I accept the consolidated MASD v5.0 Full-Project Autonomous Engineering product design, subject to the architectural reconciliation specified below.

Preserve all previously accepted v4.2 functionality and the latest accepted R1.2b production UI corrections.

Do not require individual wireframe approvals.

Reconcile the actual v5.0 HTML/CSS/JavaScript package, user guide, requirements traceability and design records.

Correct routine implementation and design inconsistencies autonomously without materially changing approved product behavior.

## 3. Architecture decision — Retain Temporal

Do not supersede the standing Temporal ownership of durable project-level workflow orchestration.

The approved architecture shall retain:

- Temporal.
- LangGraph.
- PostgreSQL.
- LiteLLM.
- Existing microservice and repository boundaries.

Temporal and LangGraph have complementary responsibilities.

### Temporal responsibilities

Temporal shall own durable project-level and work-package workflow execution, including:

- Durable workflow transitions.
- Dependency-aware execution coordination.
- Task queues.
- Worker scheduling and dispatch coordination.
- Bounded retry policies.
- Timeouts and durable timers.
- Human approval signals.
- Exception waiting.
- Cancellation coordination.
- Pause and resume semantics.
- Worker failure recovery.
- Long-running workflow recovery.
- Child workflow coordination where justified.

Implement MASD domain-specific dependency and authorization logic explicitly.

Do not assume Temporal automatically provides all MASD-specific scheduling, policy or authorization behavior.

### LangGraph responsibilities

LangGraph shall own stateful AI agent reasoning and task-level agent orchestration, including:

- Agent collaboration.
- Requirements analysis.
- Architectural reasoning.
- Planning.
- Development reasoning.
- QA reasoning.
- Security reasoning.
- Authorized tool proposals.
- Agent-state checkpoints.
- Task-level human-in-the-loop interaction where applicable.

LangGraph must not independently schedule or duplicate Temporal-owned project-level workflows.

### PostgreSQL responsibilities

PostgreSQL shall persist service-owned:

- Domain records.
- Requirements and architecture versions.
- Execution policies.
- Authorization records.
- Work-package definitions.
- Execution evidence.
- Traceability.
- Audit records.
- LangGraph checkpoints.
- Temporal persistence, using the appropriate isolated storage configuration.
- Read models and execution projections where required.

Preserve separate logical data ownership.

Do not introduce unauthorized cross-service database reads or writes.

### Orchestrator boundary

Retain the standing masd-orchestrator service boundary for durable delivery workflow ownership.

Retain masd-agent-service for logical agents and LangGraph execution.

Reuse existing repositories and implementations wherever available.

If the approved orchestrator repository has not yet been created, reconcile its implementation with the standing architecture and repository governance requirements.

Do not create unnecessary additional services.

### Execution workers

Coding-agent and execution-worker integrations shall remain isolated, scoped and explicitly authorized.

Temporal activities or approved worker interfaces shall coordinate actual external execution.

Support bounded local coding-agent execution and safe extensibility for Codex, Claude Code and future adapters.

Preserve tool, repository, filesystem, network, resource and credential boundaries.

## 4. Durable execution and side-effect safety

Do not interpret Temporal or LangGraph durability as an exactly-once guarantee for external side effects.

Implement:

- Idempotency keys.
- Stable execution identities.
- Duplicate-dispatch prevention.
- Persisted authorization evidence.
- Authorization revalidation before execution and recovery.
- Worker ownership and stale-worker fencing where applicable.
- Git and filesystem reconciliation.
- Uncertain-outcome handling.
- Bounded retry policies.
- Cancellation confirmation.
- Recovery checkpoints.
- Dependency-aware invalidation.
- Safe execution after process interruption.
- Explicit reconciliation before retrying externally consequential actions.

Ensure a recovered workflow does not repeat completed external operations unnecessarily.

Preserve all existing durable R1.2b operation safeguards.

## 5. Architecture reconciliation

Create or update the applicable ADR to formally record this owner decision.

Reconcile:

- Existing architecture documentation.
- Service boundary definitions.
- Architecture diagrams.
- v5.0 design assumptions.
- Execution manifest.
- Dependency graph.
- All 14 prepared work packages.
- All 35 v5.0 requirements.
- Acceptance criteria.
- Infrastructure deployment model.
- Security and governance controls.
- Workflow recovery and verification requirements.

The approved v5.0 product experience remains accepted. The proposed replacement of Temporal by LangGraph/PostgreSQL is not approved.

Update the execution manifest to reflect the complementary architecture.

Do not require additional approval merely for routine reconciliation of these documents.

Preserve material-exception escalation for genuinely new architectural decisions.

## 6. Local execution infrastructure

Provide reproducible local Temporal infrastructure using the existing Docker Compose deployment approach or another previously approved equivalent.

Use authorized local PostgreSQL and Ollama resources.

Do not require Temporal Cloud, LangSmith SaaS or any other paid external service.

Do not execute paid provider requests.

Verify actual Temporal, LangGraph and PostgreSQL integration rather than reporting simulated workflow behavior as production functionality.

Include workflow recovery tests that interrupt and restart workers and demonstrate safe continuation.

## 7. Branch protection

Automated GitHub branch protection remains outstanding for future merges.

Investigate and document the consolidated enforcement mechanism across applicable MASD repositories.

Do not extend the previously approved R1.2b bounded exception to new PRs.

Do not weaken or bypass independent review, security or CI requirements.

Do not make unauthorized repository visibility, subscription, billing or branch-protection changes.

Continue eligible implementation on authorized branches while future merge governance remains unresolved, provided no mandatory dependency gate is bypassed.

## 8. Full-project execution authorization

I authorize autonomous implementation of the complete remaining approved MASD product under the reconciled architecture.

Once all applicable G1 conditions are satisfied:

- Close G1 with recorded evidence.
- Proceed autonomously through G2, G3 and G4.
- Complete all eligible remaining work packages.
- Reconcile dependencies continuously.
- Correct routine failures autonomously.
- Perform periodic divergence checks.
- Maintain durable execution checkpoints.
- Preserve requirements and architecture traceability.
- Run all mandatory engineering and security gates.
- Prepare consolidated dependency-aware draft PRs.

Do not stop after individual milestones.

Do not request routine milestone-level human approvals.

Do not request additional planning approval for the 14-work-package execution manifest unless a material scope or architecture change is required.

## 9. Historical obligations and restrictions

Preserve all eight R1.1b obligations, all remaining R1.2a and R1.2b carry-forward obligations and all mandatory acceptance requirements.

No automatic merges.

No production deployment.

No paid provider requests.

No destructive protected-data operations.

No unauthorized identity recovery, realm recreation or ownership reassignment.

No security exceptions without owner approval.

No mandatory dependency or verification bypass.

## 10. Final product demonstration

Deliver the complete locally executable MASD product.

Demonstrate at least one actual bounded end-to-end autonomous software engineering workflow that:

- Completes project discovery and design.
- Establishes execution authorization.
- Schedules dependent work packages.
- Executes real coding-agent tasks.
- Produces actual source-code changes.
- Builds and tests the sample project.
- Demonstrates durable worker interruption and recovery.
- Demonstrates human-intervention handling.
- Resolves routine defects.
- Produces verification evidence.
- Reaches consolidated product acceptance.

Stop at G5 final independent review and human product acceptance, except where a genuine material exception or execution-environment boundary requires intervention.

This authorization resolves the consolidated G1 design and Temporal ownership decision.

Proceed with the complete remaining MASD product autonomously. No further routine milestone implementation prompts are required.