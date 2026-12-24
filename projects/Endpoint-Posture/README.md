# Endpoint-Posture engineering guide

This guide summarizes the project's documented architecture and operating constraints. Verify details against the exact checkout before relying on them. It does not claim current live acceptance.

## Test-phase scope

Endpoint Posture remains in **TEST PHASE ONLY**. The simulator and Windows worker are independent test paths:

1. **Simulator path:** the Spring `sim` profile generates clearly synthetic endpoint identities and measurements and uses the application's normal job/API flow. It must not start PowerShell collectors or require Windows, Cisco ISE, or AWS.
2. **Windows worker path:** an external Java worker on Windows runs the existing PowerShell collectors against an explicitly identified test endpoint and delivers results through the authenticated worker API and durable SQLite outbox. It does not run in ECS/Fargate. PowerShell execution stays disabled by default and is enabled only for a controlled test process after prerequisites are accepted.

Do not combine the paths or treat synthetic observations as endpoint collection. Do not connect to live Cisco ISE, deploy or change production AWS, or run Terraform state-changing operations. Endpoint analysis must not automatically enforce network policy or remediate endpoints.

## System shape

Documented stack: Java 21 and Spring Boot 3.5/Maven backend; PostgreSQL 16 and Flyway; Spring Security/JWT; Next.js 16, React 19, TypeScript, Tailwind and Vitest; PowerShell Windows collectors; a Java worker runtime with a durable SQLite outbox; Docker Compose for local services; Terraform for AWS. Verify the current repository and contracts before relying on this description.

## Data and control flow

Intended/documented flow is endpoint discovery and approved collection → collector/worker delivery → backend validation and identity association → stored inventory/evidence and posture evaluation → authorized API response → operator dashboard/report. Simulator input is synthetic and must remain distinguishable in identity and report provenance. The Windows path uses collected observations from the named test endpoint. Cisco ISE integration and any sharing/restriction/clear action require explicit operator authorization and audit; they are outside this test phase.

## Backend and persistence

Inspect controllers, services, repositories, DTOs, security configuration, API clients, Flyway migrations, and integration tests before changing contracts. Preserve response compatibility or document/test a migration. Do not rewrite deployed migrations; verify actual migration history first. Check deterministic ordering, bounded pagination, authorization scope, query efficiency, and indexes against observed queries. Preserve worker authentication, lease fencing, result acknowledgements, durable outbox behavior, and audit controls.

## Frontend

Trace pages through API client types to backend response shape. Preserve filters/sort/page behavior and provide loading, empty, error, refresh, and accessible navigation states. Make job failures and worker state visible without implying collection succeeded. Show simulator provenance clearly. Run existing ESLint, typecheck, Vitest, and build commands when appropriate. Do not add automatic enforcement actions.

## Worker and collectors

The PowerShell collectors require Windows. Treat the dedicated Windows service identity, loaded profile for DPAPI CurrentUser, credential provisioning/revocation, per-job isolation, lease fencing, durable outbox, result hash identity, acknowledgement validation, and restart behavior as security/availability boundaries. Do not put credentials in job specifications, arguments, logs, results, or exceptions. Use certificate-validated WinRM HTTPS on TCP 5986 for a separate target; local same-instance collection does not require inbound WinRM. A non-Windows or sandbox identity test is not Windows service acceptance.

## Deployment and security

Review Docker, CI workflows, standalone/embedded Terraform references, AWS secrets/IAM/network, ports, health checks, and runtime configuration against code. Never apply/destroy or alter live AWS. Terraform validation proves static configuration only. Do not assume a Windows EC2 instance exists. Distinguish Terraform validation from deployment acceptance. Verify the actual PowerShell execution flag/config before making claims; it must remain false by default.

## Testing and documentation

Use Maven backend and worker tests, frontend lint/typecheck/Vitest/build, and established Terraform validation as relevant. Separate unit, CI, integration, Windows host, ISE, and deployment evidence. Label results as locally verified, CI-validated, actual-Windows-host accepted, or pending/not run. Mocked ISE is not live ISE verification; non-Windows tests are not Windows service acceptance. Keep architecture, API, security, worker, setup, and operations docs aligned with code.

## Git safety

Inspect status before work and preserve every staged, unstaged, and untracked item. Do not touch or recycle existing worktrees, especially `.worktrees/pr24-release`. Do not reset/clean, rewrite history, force-push, bypass branch protection, merge, or publish without explicit authorization. Keep work scoped and review the full diff.

## Known limitations

Prior audits recorded dirty local work and merge state in `.worktrees/pr24-release`; never inspect or modify that worktree unless specifically authorized. Reverify current project status and implementation claims in the target checkout for each task. No automatic remediation is permitted.
