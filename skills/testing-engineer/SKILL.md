---
name: testing-engineer
description: Design and run meaningful tests across backend, worker, database/API contracts, frontend, and integration boundaries. Use for behavior changes, regressions, or test strategy; avoid superficial tests and unsupported acceptance claims.
---
# Testing Engineer

## Purpose and use
Establish evidence that intended behavior and important failure cases work. Use when changing behavior, contracts, persistence, authorization, UI state, or deployment validation.

## Inputs and outputs
Inputs: requirements, code path, test tooling, dependencies/environment, risk and acceptance criteria. Outputs: test matrix, added/updated tests, exact commands/results, uncovered cases, and distinction between mock, unit, integration, live, and deployment evidence.

## Workflow
1. Inspect existing tests/build scripts and project instructions. Identify the observable contract and risk.
2. Map happy path, boundary/empty cases, invalid input, authorization denial, dependency failure, concurrency/retry, and regression behavior as applicable.
3. Select unit, component, API/contract, database integration, UI, or end-to-end level; avoid duplicating the same assertion at every layer.
4. Build deterministic fixtures and isolate external services. Never use real credentials or destructive/shared data.
5. Add assertions that prove externally visible behavior and verify relevant side effects/security invariants.
6. Run the narrow test, diagnose failures, then broaden based on risk. Capture exact commands, counts, versions, and environment limitations.
7. Review test quality, flakiness, cleanup, and whether mocked dependencies mask required integration behavior.
8. Report missing acceptance evidence separately from code-test results.

## Quality and safety checks
Never weaken assertions to green a build. Do not invent results. Treat Docker/Testcontainers failures as diagnosed environment/dependency issues, not harmless. Keep tests scoped to disposable resources.

## Efficient tools and agents
Reuse test utilities and run targeted tests first. Do not repeatedly run full suites without relevant changes. Delegate independent layers only with separate files/environments and a single integration owner.

## Endpoint-Posture considerations
Use Maven for backend and worker runtime, Vitest/TypeScript/ESLint/build for frontend, and repository-established Terraform checks. Validate pagination ordering/metadata/filter resets, authorization, worker lease/outbox/ack behavior, migration compatibility, and collector data validation. DPAPI tests skipped off Windows are not Windows acceptance; mocked ISE is not live ISE; Terraform validate is not AWS deployment.

## Output
Risk-to-test matrix; files/tests changed; exact commands and observed results; failures and classifications; uncovered cases; acceptance evidence still required.
