# Security Policy

## Scope

This repository contains workflow instructions, engineering guidance, and reusable agent skills. It is not itself an agent execution service.

## Reporting a vulnerability

Please do not publish credentials, exploit details, or sensitive information in a public issue. Use GitHub's private vulnerability reporting feature when it is enabled for this repository. Otherwise, contact the repository maintainer privately through GitHub.

Include the affected file or workflow, impact, reproduction context, and a suggested mitigation where possible.

## Safe use

- Review commands before running them, especially commands that delete files, alter Git history, or change infrastructure.
- Use least-privilege credentials and keep secrets outside the repository.
- Treat generated code and agent recommendations as untrusted until reviewed and tested.
- Require explicit human approval for destructive, production, or externally visible actions.
