# Skills catalogue

Load skills on demand. The [workflow orchestrator](workflow-orchestrator/SKILL.md) selects the process and specialists for a task; do not load every skill into every session.

| Skill | Trigger | Primary output |
|---|---|---|
| [workflow-orchestrator](workflow-orchestrator/SKILL.md) | Any multi-step engineering task or when unsure where to start | Selected workflow, task ledger, quality gates |
| [architecture-design](architecture-design/SKILL.md) | Material system, interface, data, or deployment design | HLD/LLD, diagrams, trade-offs, implementation plan |
| [repository-audit](repository-audit/SKILL.md) | Onboarding, health check, or improvement request | Evidence-backed findings and priorities |
| [code-review](code-review/SKILL.md) | A concrete diff or proposed implementation exists | Prioritized defects, risks, and test gaps |
| [security-review](security-review/SKILL.md) | Identity, authorization, secrets, data, dependencies, or infrastructure changes | Threat model and actionable security findings |
| [testing-engineer](testing-engineer/SKILL.md) | Behavior change, regression, or test strategy | Test matrix, tests, exact results |
| [troubleshooting](troubleshooting/SKILL.md) | A reproducible symptom or failure | Root-cause analysis and verified fix |
| [documentation-engineer](documentation-engineer/SKILL.md) | Docs, diagrams, setup, API references, or runbooks need work | Accurate, maintainable documentation |
| [release-validation](release-validation/SKILL.md) | Release, deployment, or substantial integration | Readiness decision and blockers |

## Skill design rules

- Keep each skill focused on one responsibility and explicit about when not to use it.
- Include purpose, triggers, required context, step-by-step method, quality/safety checks, and a concrete output format.
- Prefer links to shared standards over copied policy text.
- Keep technology- and project-specific knowledge in a project profile or optional technology skill.
- State tool/runtime prerequisites and limitations. Never claim that an integration is available until verified.
- Avoid redundant skills that repeat the same workflow with different names.
