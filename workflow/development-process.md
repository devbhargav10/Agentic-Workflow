# Development process

Use the workflow that matches the task. Do not force a heavyweight process onto a one-line change, and do not skip planning or validation for a high-impact change.

## 1. Classify the task

| Task | Workflow | Required depth |
|---|---|---|
| New feature, redesign, or cross-component change | [Feature delivery](feature-delivery.md) | Requirements, design, plan, implementation, tests, review |
| Small bug fix or isolated change | [Quick change](quick-change.md) | Reproduce, minimal fix, regression test, focused review |
| Operational failure or unexpected behavior | [Incident investigation](incident-investigation.md) | Evidence, hypotheses, safe diagnostics, root cause, verification |
| Repository health or onboarding | [Repository audit skill](../skills/repository-audit/SKILL.md) | Scoped inventory, evidence, prioritized findings |
| Release or substantial integration | [Quality gates](quality-gates.md) and [release validation](../skills/release-validation/SKILL.md) | Tests, compatibility, security, documentation, rollback |

## 2. Common lifecycle

1. **Understand:** define the outcome, acceptance criteria, non-goals, constraints, and unknowns.
2. **Inspect:** read applicable instructions; inspect Git state, relevant code, tests, configuration, and docs.
3. **Plan:** identify impacted components, contracts, risks, and the smallest implementation sequence.
4. **Implement:** make focused changes in reviewable increments; preserve unrelated work.
5. **Verify:** run tests and checks that exercise the changed behavior and relevant failure paths.
6. **Review:** inspect the full diff for correctness, security, compatibility, performance, and scope.
7. **Document:** update the authoritative docs and operational instructions.
8. **Deliver:** summarize changed files, evidence, limitations, and remaining decisions.

## 3. Skill selection

Start with the [workflow orchestrator](../skills/workflow-orchestrator/SKILL.md). It should load only the specialist skills needed for the task. Do not load every skill by default.

- Architecture decisions → architecture-design.
- Repository onboarding/health → repository-audit.
- Existing diff → code-review.
- Security-sensitive change → security-review.
- Behavior or regression → testing-engineer.
- Concrete failure → troubleshooting.
- Docs and runbooks → documentation-engineer.
- Release/integration readiness → release-validation.

## 4. Human approval boundaries

The agent may prepare changes and report evidence within its granted permissions. Explicit approval is required before destructive actions, production changes, credential/configuration changes, or external delivery actions such as committing, pushing, merging, and publishing unless the user has specifically authorized that action.

## 5. Completion report

Every substantial task ends with:
- Outcome and changed files.
- Tests/checks actually run and their exact results.
- Review findings fixed and remaining.
- Unverified assumptions, blockers, and limitations.
- Any approval still required.

A task is not complete merely because files were generated or a command returned zero.
