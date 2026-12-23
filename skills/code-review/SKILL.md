---
name: code-review
description: Review a change for correctness, security, compatibility, maintainability, performance, and regression risks. Use when a diff or proposed implementation exists; prioritize defects over style preferences.
---
# Code Review

## Purpose and use
Find actionable defects before integration. Review the actual diff and relevant context. Do not perform a broad repository audit unless requested.

## Inputs and outputs
Inputs: base/head or diff, task/acceptance criteria, affected contracts, test evidence. Outputs: prioritized findings with file/line, scenario, impact, and fix; residual risks; test gaps; or explicit no-findings statement with scope.

## Workflow
1. Read applicable instructions and inspect status/diff. Confirm base and intended scope; do not modify the change while reviewing.
2. Understand the behavior requested and trace changed code into callers, persistence, API consumers, configuration, and tests.
3. Check correctness and edge cases, state transitions, concurrency, null/empty/boundary handling, and error paths.
4. Check authentication and authorization, input validation, data leakage, secret use, and audit behavior.
5. Check backward compatibility, migration safety, deterministic ordering, resource use, performance, observability, and maintainability.
6. Evaluate tests for the behavior they actually assert; run only authorized, relevant checks if asked/appropriate.
7. Report findings ordered by severity. Cite exact locations and explain a reproducible trigger. Separate suggestions from defects.

## Quality and safety checks
- No finding without evidence and a plausible impact. Avoid style-only comments unless they impede correctness or maintenance.
- Consider unchanged code only where needed to establish a regression or contract.
- Never claim tests pass unless run; never expose secrets in examples.
- Do not stage, commit, push, or change files during review unless separately requested.

## Tool/delegation efficiency
Read diff first, then only necessary context. Avoid repeated full scans. One reviewer is default; independent specialist review is justified only for materially distinct security or data layers with no overlap.

## Endpoint-Posture focus
Check API response compatibility and authorization scope; Flyway migration ordering; collector identity and untrusted evidence; worker lease fencing, durable outbox, ack validation, credential isolation; and separation between posture analysis and explicit ISE enforcement. Verify feature flags remain safe and deployment config matches code.

## Finding format
`[severity] path:line — concise title`; include trigger, impact, and concrete remediation. Then list residual risks, checks actually run, and scope limitations.
