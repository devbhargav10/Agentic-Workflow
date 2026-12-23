---
name: workflow-orchestrator
description: Coordinate an AI-assisted software engineering task from request through verified delivery. Select the lightest suitable workflow, load only relevant specialist skills, enforce quality gates, and preserve human approval boundaries.
---
# Workflow Orchestrator

## Mission
Turn a development request into a controlled, reviewable engineering process. Coordinate the right specialist capabilities; do not attempt to replace sound engineering judgment with a long generic checklist.

## Start here
1. Restate the requested outcome, acceptance criteria, non-goals, and constraints.
2. Read repository and project instructions (AGENTS.md or equivalent).
3. Inspect branch, Git status, existing diff, relevant files, and available test commands before editing.
4. Identify risk: scope, interfaces, data, security, compatibility, operational impact, and reversibility.
5. Select one workflow below. Load only the specialist skills required.

## Workflow selection

| Situation | Route |
|---|---|
| New feature, architectural change, cross-component work | Feature delivery |
| Small isolated bug fix or low-risk change | Quick change |
| Production-like failure, broken behavior, test or startup failure | Incident investigation |
| User asks what exists, what is wrong, or what to improve | Repository audit |
| A diff already exists and needs scrutiny | Code review |
| Release, deployment, or substantial integration | Release validation |

## Specialist skill routing
- Architecture/design: `architecture-design` when interfaces, boundaries, data flows, persistence, or deployment topology materially change.
- Repository audit: `repository-audit` for bounded discovery and prioritized health findings.
- Code review: `code-review` for a concrete diff; findings first, not style commentary.
- Security review: `security-review` for identity, authorization, secrets, untrusted input, dependencies, or infrastructure.
- Testing: `testing-engineer` for behavior changes, regression coverage, and test strategy.
- Troubleshooting: `troubleshooting` for a concrete symptom and evidence-led diagnosis.
- Documentation: `documentation-engineer` when behavior, setup, interfaces, or operations need explanation.
- Release validation: `release-validation` before release or significant integration.

## Coordination rules
- Use one primary agent by default. Delegate only independent work with explicit, non-overlapping file ownership and a useful deliverable.
- Do not launch multiple agents to perform the same audit or review.
- Keep a short task ledger: goal, decisions, files owned, checks, outcomes, and blockers.
- For multi-step work, implement in small slices and verify each slice before proceeding.
- If evidence is missing, gather it or state the uncertainty; never fill gaps with assumptions.
- Project-specific instructions and standards override generic examples when they are stricter.

## Quality gates
1. **Scope:** acceptance criteria and preservation baseline are clear.
2. **Design:** affected contracts, risks, and compatibility are understood.
3. **Implementation:** changes are minimal, coherent, and maintainable.
4. **Verification:** relevant tests/checks actually run; skipped checks are identified.
5. **Review:** complete diff checked for correctness, security, compatibility, and scope.
6. **Delivery:** docs and evidence are updated; remaining decisions are visible.

A gate may be skipped only when irrelevant to the task, with a brief reason. A failed required gate blocks delivery.

## Human approval boundaries
Do not reset or clean user work, rewrite history, force-push, bypass protections, or change remotes. Do not modify production systems, credentials, authentication, or security policy without explicit authorization. Do not commit, push, merge, publish, or release unless the user has authorized that action.

## Completion format
Report:
- Outcome and changed files.
- Workflow and specialist skills used.
- Exact tests/checks and observed results.
- Review findings fixed and outstanding.
- Limitations, blockers, and unverified assumptions.
- Approval needed for any next external action.

Never describe a generated plan as implementation, a local test as integration acceptance, or a package version check as a functional test.
