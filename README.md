# Agentic Workflow

A practical, customizable engineering playbook for working with AI coding agents. It brings repository understanding, planning, implementation, review, testing, security, documentation, and release validation into one repeatable process.

This repository is **the workflow's source of instructions and reusable skills**. It is not a standalone agent runtime, does not execute agents by itself, and does not claim that every third-party tool is installed or integrated.

## What it provides

- **A workflow coordinator** that selects the right process and specialist skills for each task.
- **Eight specialist skills** for architecture, repository audits, code review, security, testing, troubleshooting, documentation, and release validation.
- **Engineering standards** for coding, security, testing, documentation, and Git safety.
- **Task workflows** for feature delivery, quick changes, incident investigation, and quality gates.
- **Project-specific context** kept separate from reusable engineering guidance.

## The engineering loop

```mermaid
flowchart TD
    A[Request and acceptance criteria] --> B[Understand repository and constraints]
    B --> C{Choose workflow}
    C -->|Feature or substantial change| D[Plan and design]
    C -->|Small change| E[Focused implementation]
    C -->|Failure or incident| F[Evidence-led diagnosis]
    C -->|Health assessment| G[Scoped repository audit]
    D --> H[Implement in small increments]
    E --> I[Review and test]
    F --> H
    G --> J[Prioritized findings]
    H --> I
    I --> K{Quality gates pass?}
    K -->|No| L[Fix or report blocker]
    L --> I
    K -->|Yes| M[Document and prepare delivery]
    M --> N[Human review and approval]
```

The process is intentionally **human-supervised**. Agents can inspect, plan, implement, and validate within the permissions granted to them. Destructive operations, production changes, commits, pushes, merges, and releases remain subject to the user's explicit instructions and repository policy.

## Quick start

1. Clone this repository.
2. Read [AGENTS.md](AGENTS.md) and the [development process](workflow/development-process.md).
3. Read the [skill catalogue](skills/README.md).
4. Make the skills available to your coding-agent harness using its documented skill-discovery mechanism. Do not assume that copying files proves the application has indexed them.
5. For a task, invoke the [workflow coordinator](skills/workflow-orchestrator/SKILL.md), or load the one specialist skill that matches the work.
6. Follow the [quality gates](workflow/quality-gates.md) and report exactly which checks ran.

## Reusable skills

| Skill | Use it when |
|---|---|
| [Workflow orchestrator](skills/workflow-orchestrator/SKILL.md) | Selecting and coordinating an end-to-end task workflow |
| [Architecture design](skills/architecture-design/SKILL.md) | Material system, interface, data, or trust-boundary changes |
| [Repository audit](skills/repository-audit/SKILL.md) | Understanding repository health and prioritizing improvements |
| [Code review](skills/code-review/SKILL.md) | Reviewing a proposed diff for defects and regressions |
| [Security review](skills/security-review/SKILL.md) | Reviewing identity, authorization, data, dependencies, or infrastructure |
| [Testing engineer](skills/testing-engineer/SKILL.md) | Designing and running meaningful tests |
| [Troubleshooting](skills/troubleshooting/SKILL.md) | Diagnosing a concrete failure from evidence |
| [Documentation engineer](skills/documentation-engineer/SKILL.md) | Updating technical and operational documentation |
| [Release validation](skills/release-validation/SKILL.md) | Assessing readiness before a release or integration |

## Repository layout

```text
.
├── AGENTS.md                 # Global working rules
├── instructions/             # Coding, security, testing, docs, and Git standards
├── skills/                   # Reusable coordinator and specialist skills
├── workflow/                 # Task lifecycle and quality-gate playbooks
└── projects/                 # Optional project-specific context and constraints
```

## Validate the repository\n\nRun the standard-library validation script locally:\n\n```powershell\npython scripts/validate_repo.py\n```\n\nThe same check runs in GitHub Actions for pull requests and pushes to `main`. It validates local Markdown links, fenced code blocks, and Agent Skill frontmatter; it is a structural check, not a substitute for application tests or a full Markdown style linter.\n\n## Customize it

Keep reusable engineering behavior in `skills/`, `instructions/`, and `workflow/`. Keep stack-specific conventions, architecture, commands, and domain rules in a project profile under `projects/<project-name>/`. Load a project profile only when working in that project.

Prefer one authoritative document per topic. Link to it instead of maintaining copied versions that drift.

## Safety and operating principles

- Inspect the current branch, status, diff, and applicable instructions before editing.
- Preserve existing staged, unstaged, and untracked work.
- Use the smallest change that satisfies the acceptance criteria.
- Treat agent output as a proposal until reviewed and verified.
- Separate authentication from authorization; protect secrets and sensitive data.
- Run deterministic tests and checks appropriate to the change.
- Distinguish implemented, tested, CI-validated, integration-tested, and live-accepted behavior.
- Never claim a tool, integration, test, or deployment works without evidence.
- Do not reset, clean, rewrite history, force-push, or bypass protections.
- Do not commit, push, merge, publish, or change live systems unless explicitly authorized.

## Current scope

The repository provides documentation and skill instructions. Any automation, model integration, tool installation, or application-level skill discovery must be configured and verified separately in the target environment.
