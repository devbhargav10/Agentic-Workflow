---
name: security-review
description: Review a design, code change, or deployment for practical security weaknesses across identity, access, data, dependencies, logs, and infrastructure. Use for security-sensitive changes or scoped risk review.
---
# Security Review

## Purpose and use
Identify exploitable or material security risk with practical mitigations. Use for auth, credential, data, network, dependency, worker, or infrastructure changes. Do not label ordinary uncertainty a vulnerability.

## Inputs and outputs
Inputs: scope and diff/design, assets, actors, trust boundaries, deployment context, threat assumptions. Outputs: threat model, evidence-backed prioritized findings, impact/conditions, mitigation, verification plan, and unresolved dependencies.

## Workflow
1. Read instructions and inspect scope/status. Define assets, actor capabilities, trust boundaries, and attacker goals.
2. Trace authentication (who is the actor) separately from authorization (what this actor may do and to which resource).
3. Review secrets lifecycle, storage, delivery, rotation/revocation, process exposure, logs, backups, and audit trail.
4. Review input validation, injection, serialization, SSRF/network paths, resource bounds, error behavior, and data retention.
5. Review dependency integrity/vulnerabilities, transport security, IAM/roles, network exposure, and secure defaults.
6. Check negative tests and operational failure/partial-recovery cases; verify evidence level.
7. Rank findings by severity and exploit preconditions. Propose the smallest effective mitigations and tests.

## Quality and safety checks
Do not access/use credentials or live systems without authorization. Never print secrets. Do not weaken an existing security boundary to make a test pass. Separate confirmed defect, risk, and missing evidence. No automatic policy enforcement.

## Efficient tools and delegation
Scope scans to changed/relevant files and manifests. Use approved scanners only when available; report tool/version/configuration and results. Delegate only disjoint layers (for example app auth versus IaC IAM) with a shared threat model; one lead reconciles.

## Endpoint-Posture considerations
Review worker enrollment/authentication, lease fencing, job scope, credential delivery and Windows identity/DPAPI, SQLite outbox and ack validation, evidence retention, JWT/API authorization, tenant/resource checks, ISE operator actions, and AWS task/IAM/Secrets Manager boundaries. Credentials must not appear in job specs, process arguments, logs, or result payloads. Collection is not authorization to enforce network policy.

## Finding format
Severity and evidence; affected asset/boundary; attack preconditions and impact; recommended mitigation; regression/acceptance check; residual uncertainty.
