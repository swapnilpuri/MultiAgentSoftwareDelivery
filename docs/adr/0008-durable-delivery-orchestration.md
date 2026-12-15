# ADR 0008 — Durable delivery orchestration

Status: approved architecture, reaffirmed by owner recovery v1.0.6.

Authority: [G1 authorization v1.0.4](../autonomous-execution/authority/g1-authorization-v1.0.4.md)
and [recovery v1.0.6](../autonomous-execution/authority/recovery-v1.0.6.md).

Temporal owns durable project and work-package orchestration. Agent Service uses
LangGraph for task-level reasoning. Each service owns its PostgreSQL persistence;
other services use versioned APIs rather than accessing its database. Angular,
FastAPI, Keycloak and versioned OpenAPI boundaries remain in force.

Project Service owns project policy and application execution authorization.
Orchestrator must validate current authorized scope, repository baselines, policy,
budgets and revisions before dispatch. A workflow or checkpoint alone conveys no
execution authority. Workers must deny unavailable, stale or revoked authority;
task reasoning cannot grant itself additional permissions.

The historical Orchestrator implementation is quarantined. A new independent
local implementation is authorized; its remote repository and publication
disposition remain a separate governance decision. This ADR records the existing
owner architecture decision and gives no completion credit to historical code.

Accepted v5 design prototypes illustrate product interactions. Their proposed
replacement of durable Temporal orchestration with LangGraph is superseded by
the explicit G1 architecture decision. Prototype data is not execution evidence.
