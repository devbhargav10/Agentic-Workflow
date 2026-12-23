---
name: architecture-design
description: Design or review meaningful system boundaries, component responsibilities, data flows, security boundaries, and HLD/LLD for Endpoint-Posture and other software. Use for cross-component or high-impact changes; skip for routine isolated edits.
---
# Architecture Design

## Purpose and use
Turn requirements into an evidence-based design with explicit tradeoffs, data flows, failure behavior, and reviewable diagrams. Use when adding a service, changing trust/data boundaries, changing persistence/API contracts, or making a significant deployment/scaling decision. Do not use for a small local defect with an established pattern.

## Inputs and outputs
Inputs: user goals and constraints, acceptance criteria, existing code/config/docs, runtime/deployment limits, security and compatibility requirements. Outputs: assumptions/questions, component boundaries, HLD, relevant LLD, Mermaid diagrams, decision record, risks/failure scenarios, implementation and verification plan.

## Workflow
1. Read applicable AGENTS.md and inspect relevant repository status before reading implementation. Establish current behavior from code, not roadmap alone.
2. Clarify actors, use cases, non-goals, scale, availability, data sensitivity, and compatibility constraints. Mark unknowns.
3. Map components, ownership, interfaces, trust boundaries, and authoritative data. Trace request/data flow and error paths.
4. Compare at least the viable design options; state why the selected option fits, its costs, and alternatives rejected.
5. Produce an HLD and only the necessary LLD: API/schema/event contracts, lifecycle/state transitions, concurrency, retries/idempotency, observability, deployment, and rollback.
6. Draw Mermaid context/component/sequence/data-flow diagrams where they reduce ambiguity. Label external systems and trust boundaries.
7. Threat-model the design, including credential, authorization, failure, and abuse cases. Identify performance/capacity assumptions.
8. Define staged implementation, tests, migration/compatibility, and operational acceptance. Review with affected owners before implementation when a material decision is unapproved.

## Quality and safety checks
- Every important requirement maps to a component and verifiable acceptance criterion.
- Separate analysis/collection from enforcement where the product requires explicit operator action.
- State data ownership, identity binding, authorization checks, failure/recovery behavior, and audit trail.
- Do not invent implementation or vendor behavior; mark assumptions and cite authoritative sources.
- Avoid new frameworks/services where existing components suffice. Never alter live infrastructure during design validation.

## Tool and delegation efficiency
Search relevant files first, batch independent reads, and keep a short decision ledger. Use Lavish AXI only when a visual/interactive artifact materially helps and its runtime is compatible. Delegate only independent component reviews with disjoint scope; one lead owns final architecture.

## Endpoint-Posture considerations
The documented system spans a Next.js/TypeScript UI, Java/Spring API, PostgreSQL/Flyway, Windows collectors/worker, and AWS Terraform. Verify actual boundaries and state from the chosen checkout. Cisco ISE supplies discovery and explicit actions; never introduce automatic network enforcement. Windows worker identity, credential lifecycle, durable outbox/acknowledgement, API authorization, and separate worker deployment are design-critical. Do not claim live ISE/Windows/AWS acceptance without evidence.

## Deliverable template
Context and goals; constraints/assumptions; current-state evidence; proposed HLD; contracts/LLD; Mermaid; decisions and alternatives; security/failure/performance risks; migration/deployment/rollback; test and acceptance plan; unresolved questions.
