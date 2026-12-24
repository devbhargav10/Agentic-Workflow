# Endpoint-Posture project instructions

Before work, inspect the exact requested files and Git status; preserve all existing dirty/untracked content and avoid unrelated repositories/worktrees. Do not touch `.worktrees/pr24-release` or recycle any worktree.

This project is **TEST PHASE ONLY**. Keep the two test paths independent:
- The Spring `sim` profile uses synthetic data through the application job flow and must not activate the local PowerShell process runner.
- Real PowerShell collection requires a Windows worker and explicitly identified test endpoint. Execution is disabled by default; only enable it in a controlled acceptance process after prerequisites pass.

Do not connect to live Cisco ISE or deploy/change production AWS. Do not run Terraform apply, destroy, import, state migration, or other state-changing operation. Do not claim an EC2 instance exists unless verified. No automatic endpoint restriction, network enforcement, or remediation is permitted.

Follow `../../AGENTS.md` and the shared coding/security/testing/documentation/Git standards. Verify actual checkout state before relying on the documented Java/Spring + PostgreSQL/Flyway backend, Next.js/TypeScript frontend, PowerShell/Java Windows worker, and standalone Terraform blueprint.

Maintain API compatibility, deterministic bounded queries, migration history, authentication and authorization scope, worker lease fencing, idempotent result acknowledgement, durable delivery, and audit controls. Never expose credentials through specs, arguments, logs, errors, or results. Keep collection and analysis separate from explicitly authorized and audited ISE sharing or enforcement actions.

Use existing dependencies/tooling. Relevant documented commands include `mvn -f backend/pom.xml test`, `mvn -f worker-runtime/pom.xml test`, and from `frontend`: lint, typecheck, Vitest, and build scripts. Confirm package scripts before running. Terraform validation is not AWS acceptance. Mocked ISE is not live verification; non-Windows tests are not Windows service acceptance. Clearly label local, CI, Windows-host, live integration, and pending evidence.

Do not run live AWS changes, change credentials/configuration, alter Git remotes, reset/clean, rewrite history, commit, push, merge, publish, or bypass review requirements without explicit authorization. Report exact evidence and limitations.
