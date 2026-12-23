---
name: release-validation
description: Verify a proposed release or substantial change against repository state, tests, security, documentation, migrations, and deployment readiness. Use before release decisions; never push, merge, or publish without approval.
---
# Release Validation

## Purpose and use
Produce a factual readiness decision and actionable blocker list. Use before a release, deployment, PR completion, or significant integration. For a small isolated edit, use targeted checks instead.

## Inputs and outputs
Inputs: release scope/version, branch/base, acceptance criteria, deployment target, allowed commands, prior CI evidence. Outputs: status/diff summary, checks/results, migration and deployment assessment, rollback plan, blockers, approval boundary, and readiness classification.

## Workflow
1. Read instructions; inspect branch, status, staged/unstaged/untracked files, and diff. Stop before any action that risks user work.
2. Confirm change scope, version/commit, required CI/reviews, release notes, API compatibility, dependency and configuration changes.
3. Run relevant build, tests, lint, typecheck, scans, and documentation checks with exact commands; classify each result.
4. Review secrets, authorization, flags, generated artifacts, migration ordering/rollback, data compatibility, and external dependencies.
5. Verify deployment contract: images, ports, health checks, environment/secrets, IAM, network, observability, backups, and operational prerequisites.
6. Prepare staged rollout and rollback/recovery steps. Never apply live infrastructure or migrations without explicit authorization.
7. Classify readiness: ready for review, blocked, or accepted only with evidence. Separate CI/integration/live/deployment acceptance.
8. Report exact changed files, evidence, limitations, unresolved owners, and any action requiring approval.

## Quality and safety checks
Do not reset, clean, rewrite, push, merge, publish, or bypass protections. Scan outputs for secrets without printing them. Never claim a green CI or live result without direct evidence.

## Efficient tools and agents
Use existing CI results if tied to the exact commit and still current. Run narrow checks before full pipelines. A second reviewer is useful for independent release/security review only when the scope justifies it; avoid redundant orchestration.

## Endpoint-Posture considerations
Check frontend/backend contract, DB migrations, worker service prerequisites and credential lifecycle, collection/enforcement boundary, feature flags, Terraform-to-app names/ports/secrets/IAM, and external ISE/Windows/AWS acceptance. Worker remains outside ECS. Terraform validation alone does not authorize or prove deployment.

## Final report
Scope/commit; Git state; checks and outcomes; security and compatibility; migration/deployment/rollback; evidence level; blockers; approval needed; recommendation.
