# DevBhargav Agent Engineering

A shared, vendor-neutral engineering playbook for the existing Codex and Antigravity setup. This directory is the canonical source for standards, workflows, skills, and Endpoint-Posture guidance. It does not replace either application or its authentication/model settings.

## Use
- Read `AGENTS.md` for global working rules.
- Read `projects/Endpoint-Posture/AGENTS.md` when working in that project.
- Use a skill in `skills/<name>/SKILL.md` only when the task matches its trigger.
- Follow `workflow/development-process.md`; use `workflow/quality-gates.md` for validation scope.

## Integration status
The shared skills live here. Codex officially discovers user skills in `~/.agents/skills`; Antigravity officially supports `~/.agents/skills` as a personal skills location. Because this directory is not itself that path, integrations are tracked in `audit/installation-report.md`. Do not assume app discovery until the separately recorded validation confirms it.

Third-party tools are documented, not replaced: Treehouse, No Mistakes, and Lavish AXI are existing installs. Quota AXI is deferred pending runtime/package review. Firstmate is intentionally not installed.
