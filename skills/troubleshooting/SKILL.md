---
name: troubleshooting
description: Diagnose a concrete software or operational symptom using evidence, controlled hypotheses, and reproducible verification. Use when behavior is failing or unclear; do not guess a fix from symptoms alone.
---
# Troubleshooting

## Purpose and use
Find the root cause while preserving state and minimizing risky experiments. Use for reproducible errors, regressions, startup/connectivity failures, or test failures.

## Inputs and outputs
Inputs: symptom, expected/actual behavior, environment/version, time and scope, logs or error text with secrets removed, recent changes. Outputs: evidence timeline, ranked hypotheses, tests performed, root cause or remaining uncertainty, fix, verification, and prevention note.

## Workflow
1. Restate symptom and impact. Record known-good/known-bad versions and constraints; inspect repo status before any edit.
2. Capture exact error and minimal relevant logs/config while redacting secrets and personal data. Confirm environment and command.
3. Build a small hypothesis list. Choose the cheapest safe observation that distinguishes hypotheses.
4. Change one variable at a time. Prefer read-only checks and disposable reproductions. Avoid destructive resets, cleanup, broad upgrades, and live changes.
5. Trace the failure through layers and identify the earliest incorrect state or violated contract.
6. Implement the smallest fix only when authorized and evidence supports it. Add a regression test for the root cause.
7. Rerun the reproduction and relevant regression checks; compare outcome with baseline.
8. Document cause, evidence, fix, residual risk, and operational recovery. If unresolved, state the next evidence needed.

## Quality and safety checks
Never invent logs/results. Distinguish root cause from correlation. Preserve user data and worktrees. Do not disclose credentials. Escalate live infrastructure or credential changes rather than experimenting.

## Efficient tools and agents
Start with exact command/error and targeted searches. Do not rerun an expensive failing pipeline without a change or diagnostic reason. Delegate only independent hypotheses that use separate environments/data; avoid parallel experiments that mutate the same state.

## Endpoint-Posture considerations
Windows CIM/WinRM/DCOM, Windows service identity and DPAPI CurrentUser context are environment-sensitive. A Linux/unit test cannot establish Windows service acceptance. Distinguish mocked ISE from live ISE, Terraform validation from AWS deployment, and local test delivery from real worker result acknowledgement.

## Report
Symptom; environment; evidence; hypotheses and discriminating tests; root cause/uncertainty; fix; exact verification results; residual risk and next action.
