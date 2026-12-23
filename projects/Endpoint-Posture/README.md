# Endpoint-Posture engineering guide

This shared guide documents the project from the prior environment audit and project documentation reviewed then. Verify each detail against the exact checkout before relying on it; this guide does not claim current live acceptance.

## System shape
Documented stack: Java 21 and Spring Boot 3.5/Maven backend; PostgreSQL 16 and Flyway; Spring Security/JWT; Next.js 16, React 19, TypeScript, Tailwind and Vitest; PowerShell Windows collectors; a Java worker runtime with a durable SQLite outbox; Docker Compose for local services; Terraform for AWS. The Windows worker is a separate deployment concern, not an ECS Fargate workload.

## Data and control flow
Intended/documented flow is endpoint discovery and approved collection → collector/worker delivery → backend validation and identity association → stored inventory/evidence and posture evaluation → authorized API response → operator dashboard/report. Verify actual implementation and contracts per task. Cisco ISE discovery/integration and any sharing/restriction/clear action must remain explicit operator-authorized and audited. Analysis must never automatically enforce network policy.

## Backend and persistence
Inspect controllers, services, repositories, DTOs, security configuration, API clients, Flyway migrations, and integration tests before changing contracts. Preserve response compatibility or document/test a migration. Do not rewrite deployed migrations; verify actual migration history first. Check deterministic ordering, bounded pagination, authorization scope, query efficiency, and indexes against observed queries.

## Frontend
Trace pages through API client types to backend response shape. Preserve filters/sort/page behavior and provide loading, empty, error, refresh, and accessible navigation states. Run existing ESLint, typecheck, Vitest, and build commands when appropriate.

## Worker and collectors
Treat Windows account, service identity, DPAPI CurrentUser, credential provisioning/revocation, per-job isolation, lease fencing, durable outbox, hash identity, ack validation, and restart behavior as security/availability boundaries. Do not put credentials in job specifications, arguments, logs, results, or exceptions. A non-Windows unit test does not prove service acceptance.

## Deployment and security
Review Docker, CI workflows, standalone/embedded Terraform references, AWS secrets/IAM/network, ports, health checks, and runtime configuration against code. Never apply/destroy or alter live AWS. Distinguish Terraform validation from deployment acceptance. Collection remains disabled until the stated acceptance criteria are met; verify the actual flag/config before making claims.

## Testing and documentation
Use Maven backend and worker tests, frontend lint/typecheck/Vitest/build, and established Terraform validation as relevant. Separate unit, CI, integration, Windows/ISE live, and deployment evidence. Keep architecture, API, security, worker, setup, and operations docs aligned with code.

## Git safety
Inspect status before work and preserve every dirty/untracked item. Do not touch or recycle existing worktrees, especially `.worktrees/pr24-release`; do not reset/clean, rewrite history, change remotes, commit, push, merge, or publish without explicit authorization. Keep work scoped and review full diff.

## Known limitations
Prior audit recorded dirty local work and a merge state in `.worktrees/pr24-release`; this phase must not inspect or modify that worktree. Current project status and implementation claims must be reverified in scope when a future authorized task begins. No automatic remediation is permitted.
