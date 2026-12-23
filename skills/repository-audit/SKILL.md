---
name: repository-audit
description: Perform a scoped, evidence-based review of repository structure, implementation, dependencies, configuration, risks, tests, and documentation. Use for onboarding, health checks, or before substantial changes; do not rewrite code merely because it could be improved.
---
# Repository Audit

## Purpose and use
Explain what exists, how it works, and the highest-value gaps without changing behavior. Use when asked to assess a repository or a bounded subsystem. Do not use as a substitute for targeted debugging or code review of a known diff.

## Inputs and outputs
Inputs: repository path, audit question, allowed scope, baseline/branch, constraints. Outputs: scope/method, component map, evidence-backed findings with severity and paths/lines, strengths, uncertainties, prioritized actions, commands/results, and explicit exclusions.

## Workflow
1. Read root/project instructions and inspect `git status`, branch, and relevant diff. Preserve uncommitted/untracked work; never inspect out-of-scope projects.
2. Define the audit boundary and inventory relevant directories, manifests, build/test/CI, deployment, schema/migrations, and docs.
3. Trace key runtime paths from entry point through validation, authorization, business logic, persistence, output, and UI/consumer.
4. Review dependency declarations/lockfiles and configuration for version drift, defaults, secrets exposure, and environment assumptions. Do not print secret values.
5. Check test coverage and CI behavior, distinguishing absent evidence from failed checks. Inspect docs against implementation.
6. Record architectural inconsistencies, duplication, lifecycle/error gaps, compatibility risks, and operational dependencies with evidence.
7. Prioritize by impact, likelihood, effort, and dependency. Recommend smallest useful next steps; do not make unsolicited broad changes.
8. Review findings for false positives and state unknowns and audit limitations.

## Quality and safety checks
- Every finding cites a path and line or exact configuration/command evidence.
- Separate confirmed defects, risks, and questions. Avoid unsupported vulnerability claims.
- Check migrations in history order; never rewrite deployed migrations.
- Do not execute installers, destructive commands, migrations, cloud changes, or project workflows without authorization.
- Do not reveal secrets or infer passing tests from configuration alone.

## Efficient tool use
Use `rg --files`/targeted search and bounded reads. Batch independent read-only checks; avoid dumping generated/vendor trees. Reuse prior evidence only if the revision is unchanged. Delegate only distinct subsystems with explicit file ownership; consolidate and verify findings centrally.

## Endpoint-Posture focus
Trace collector output to ingestion, device identity, validation, posture/compliance decision, API, dashboard, and audit evidence. Review worker enrollment/authentication, job isolation, durable result delivery, and explicit ISE operator actions. Treat architecture docs as claims to verify, not proof of implementation.

## Output
Scope and baseline; architecture map; findings ordered by priority (evidence, impact, recommendation); tests/commands and actual outcomes; strengths; limitations; next steps.
