# Incident investigation workflow

Use when a system, service, test, integration, or user-visible behavior is failing or materially degraded.

## 1. Establish the facts
- Record expected versus actual behavior, impact, scope, start time, environment, versions, and recent changes.
- Preserve the original error and relevant logs while redacting secrets and personal data.
- Inspect current repository and operational state before changing anything.

## 2. Form hypotheses
- Trace the failing path across relevant components and trust boundaries.
- List a small number of plausible causes and the evidence that would distinguish them.
- Prioritize cheap, read-only, low-risk observations.

## 3. Diagnose safely
- Change one variable at a time and prefer a disposable reproduction.
- Avoid resets, broad upgrades, destructive cleanup, production changes, and credential changes.
- Record commands, observations, timestamps, and outcomes so the diagnosis is reproducible.

## 4. Correct and verify
- Implement the smallest evidence-supported fix when authorized.
- Add a regression test for the earliest incorrect state or violated contract.
- Re-run the reproduction and relevant regression checks; compare against the baseline.
- For live incidents, follow the system's incident and change-control procedures.

## 5. Close the loop
Report impact, timeline, root cause or remaining uncertainty, evidence, fix, verification, residual risk, and prevention actions. Distinguish a confirmed root cause from a plausible hypothesis.
