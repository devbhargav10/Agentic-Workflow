# Endpoint-Posture project instructions

Before work, inspect the exact requested files and Git status; preserve all existing dirty/untracked content and avoid unrelated repositories/worktrees. Do not touch `.worktrees/pr24-release` or recycle any worktree.

Follow `../../AGENTS.md` and the shared coding/security/testing/documentation/Git standards. This project is a Java/Spring + PostgreSQL/Flyway backend, Next.js/TypeScript frontend, PowerShell/Java Windows collection worker, and AWS Terraform estate according to reviewed project documentation; verify actual checkout state before relying on that description.

Maintain API compatibility, deterministic bounded queries, migration history, authorization scope, worker lease fencing and durable delivery. Never expose credentials through specs, arguments, logs, errors, or results. Keep endpoint collection/analysis separate from explicitly authorized and audited ISE sharing or enforcement actions. Do not introduce automatic network remediation.

Use existing dependencies/tooling. Relevant documented commands include `mvn -f backend/pom.xml test`, `mvn -f worker-runtime/pom.xml test`, and from `frontend`: lint, typecheck, Vitest, and build scripts. Confirm package scripts before running. Terraform validation is not AWS acceptance. Mocked ISE is not live verification; non-Windows tests are not Windows service acceptance.

Do not run live AWS changes, change credentials/configuration, alter Git remotes, reset/clean, rewrite history, commit, push, merge, publish, or bypass review requirements without explicit authorization. Report exact evidence and limitations.
