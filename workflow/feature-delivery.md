# Feature delivery workflow

Use for new features, significant refactors, cross-component changes, and work with meaningful architectural or compatibility risk.

## Phase 1 — Discover and define
- Read repository/project instructions and inspect Git state.
- Trace the existing behavior and relevant tests before proposing a design.
- Capture the user problem, actors, user stories or scenarios, acceptance criteria, non-goals, and constraints.
- Identify unknowns that materially affect the design; ask only the blocking questions.

**Exit condition:** the requested outcome and acceptance criteria are testable.

## Phase 2 — Design and plan
- Load `architecture-design` when component boundaries, interfaces, data, persistence, security, or deployment changes.
- Compare viable options and explain trade-offs; avoid unnecessary services and dependencies.
- Define contracts, state transitions, failure behavior, authorization, migration/compatibility, observability, and rollback where relevant.
- Break work into small vertical slices with a verification step for each.
- Record decisions only when they are durable and useful; do not create paperwork for trivial choices.

**Exit condition:** implementation sequence, affected files/components, risks, and verification strategy are understood.

## Phase 3 — Implement incrementally
- Make the smallest end-to-end slice first.
- Follow existing patterns and keep unrelated cleanup out of the feature diff.
- Add tests alongside behavior; avoid deferring all tests until the end.
- Keep generated files and dependencies intentional.
- Reassess the plan when new evidence changes assumptions.

**Exit condition:** the requested behavior is implemented and local checks for each slice are complete.

## Phase 4 — Verify and review
- Load `testing-engineer` for test design and meaningful regression coverage.
- Load `security-review` when trust boundaries, identity, data, dependencies, or infrastructure are affected.
- Load `code-review` against the complete diff.
- Run the narrowest relevant checks, then broaden according to risk.
- Fix findings or document why a finding is not applicable.

**Exit condition:** required checks pass, or blockers are explicitly recorded.

## Phase 5 — Document and deliver
- Update the authoritative docs, configuration examples, and operational notes.
- Check compatibility, migrations, feature flags, logs, metrics, and rollback for deployment-impacting changes.
- Produce a concise completion report with exact evidence and limitations.
- Stop at the approval boundary for commit, push, merge, deployment, or release.

## Expected artifacts
Only create artifacts that add durable value: a short implementation plan for substantial work, architecture decision records for lasting decisions, tests for behavior, and documentation needed to operate or maintain the feature.
