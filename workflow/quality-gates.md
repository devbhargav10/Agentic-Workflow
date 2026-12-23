# Quality gates

Quality gates are evidence checkpoints, not a checklist to run blindly. Apply the gates that match the risk and record skipped gates with a reason.

## Gate 0 — Scope and preservation
- Acceptance criteria and non-goals are clear.
- Applicable instructions and project profile are read.
- Branch, status, staged/unstaged/untracked files, and relevant diff are inspected.
- Existing user work and protected worktrees are preserved.

## Gate 1 — Design and implementation
- Changed behavior is traceable to a requirement.
- Interfaces, authorization, data ownership, and failure behavior are understood.
- Compatibility and migration implications are addressed.
- Implementation is focused; no speculative dependency or abstraction is introduced.
- Project conventions and supported runtime versions are respected.

## Gate 2 — Verification
Select checks by risk:
- Unit/component tests for changed logic.
- Integration/contract tests for affected component boundaries.
- Typecheck, lint, formatting, build, or static analysis where configured.
- Negative tests for invalid input, denied access, and dependency failures.
- Migration/configuration validation for data or deployment changes.

Record exact commands, exit status, counts, and relevant environment limitations. A skipped test is not a pass.

## Gate 3 — Review and security
- Review the complete diff, not just the last edited file.
- Check secrets, permissions, input validation, error handling, logging, dependency changes, resource bounds, and accidental scope.
- Findings include evidence, impact, and a practical remediation.
- No style-only churn or unsupported security claims.

## Gate 4 — Documentation and operations
- The authoritative docs match the implementation.
- Setup commands, configuration, prerequisites, and recovery steps are accurate.
- Deployment-impacting changes include health checks, observability, backup/recovery, and rollback considerations.
- Diagrams have editable source and reflect actual boundaries.

## Gate 5 — Delivery readiness
Classify the result accurately:
- **Ready for review:** local implementation and relevant checks are complete; human review remains.
- **Blocked:** a required check, decision, or dependency prevents safe delivery.
- **Accepted:** explicit acceptance criteria and required external/live evidence are satisfied.

Do not label a change production-ready based only on compilation or unit tests.

## Non-negotiable boundaries
Never reset/clean user work, rewrite history, force-push, bypass branch protections, or expose secrets. Do not commit, push, merge, publish, apply infrastructure, or run destructive migrations without explicit authorization.
