# Compatibility report

Status: Phase B findings, carried forward 2026-12-23.

## Discovery mechanisms
Official Antigravity docs describe user/workspace customization locations and support `~/.agents/skills`; official Codex docs describe `~/.codex/AGENTS.md`, project `AGENTS.md`, and user skills under `~/.agents/skills`. Their global instruction mechanisms are separate. Sources: [Antigravity discovery](https://antigravity.google/docs/customization-discovery/), [Antigravity skills](https://antigravity.google/docs/skills/), [Antigravity rules](https://antigravity.google/docs/rules/), [Codex AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Codex skills](https://developers.openai.com/codex/skills/).

## Existing 16 user skills and reuse
| Skill | Disposition |
|---|---|
| amplicode-install | Not reused; different IDE installer. |
| codefmt | Narrow formatting reference for testing/release workflows. |
| connekt-script-writer | Not reused; specialized Kotlin HTTP automation. |
| coverage | Narrow testing/release reference; verify project commands. |
| crud-rest-controller | Narrow Spring task only. |
| dto-creator | Narrow DTO task only. |
| java-debug | Limited troubleshooting reference; IntelliJ-specific. |
| kafka-configuration | Not reused; no established project need. |
| mapper-creator | Narrow mapper task only. |
| mutation-testing | Not reused; Gradle/PIT-specific. |
| run-tests | Not reused as a main workflow; Gradle-specific. |
| spring-data-jdbc | Narrow JDBC task only. |
| spring-data-jpa | Narrow JPA task only. |
| spring-explore | Partial architecture/repository-audit reference; Amplicode MCP preflight may not be available. |
| spring-planning | Partial planning reference; Amplicode MCP preflight may not be available. |
| spring-security-configuration | Narrow implementation reference, not broad security review. |

The eight shared skills fill cross-stack workflow gaps; they should link to narrow existing skills rather than duplicate their specialist instructions.

## Tool status
- Treehouse 1.1.0 installed; command responds with help; Node requirement is compatible with observed Node 20.18.0. Do not reinstall.
- No Mistakes 0.116.0 installed; `--version` works. Official Windows installer changes user PATH and restarts a daemon. Do not reinstall or initialize.
- Lavish AXI 0.1.103 installed; bundled `lavish` skill exists. Package engine requires Node >=22; installed Node is 20.18.0. Beyond `--version`, CLI sends limited anonymous telemetry per its README. Do not reinstall or run interactive CLI pending compatibility decision.
- Quota AXI absent. npm reports 0.1.74 and Node >=22.19; exact published package artifact differs from stale repository package metadata observed earlier. Do not install until independently inspected. Current Node is incompatible.
- Firstmate remains uninstalled by instruction.

Official install references: [Lavish](https://github.com/kunchenguid/lavish-axi), [No Mistakes install](https://kunchenguid.github.io/no-mistakes/start-here/installation/), [Quota AXI](https://github.com/kunchenguid/quota-axi), [Treehouse](https://github.com/kunchenguid/treehouse), [AXI principles](https://github.com/kunchenguid/axi).

## Explicit limitations
No Node upgrade, PATH/environment changes, authentication/model changes, MCP changes, system-wide installation, No Mistakes init, or Firstmate install is part of this work. Quota package verification remains deferred.

## Relocation compatibility addendum (2026-12-23)

- **PASS** The new workspace contains all required standards, workflows, Endpoint-Posture guidance, four reports, and eight shared skill manifests. The previous workspace path is absent.
- **PASS** The 16 integration junctions now resolve to the new canonical targets. Each target manifest is readable and matches its skill folder name. No shared skill name overlaps the existing 16 user skills.
- **PASS** Existing tools retained: Treehouse 1.1.0, No Mistakes 0.116.0, Lavish AXI 0.1.103. Treehouse returned status successfully in a temporary Git repository. `no-mistakes skill no-mistakes` returned its embedded Agent Skill instructions. No Mistakes was not initialized.
- **DEFERRED** Lavish AXI includes a reusable `skills/lavish/SKILL.md`, but its installed package declares Node `>=22`; the preserved runtime is Node 20.18.0. The skill points to the incompatible CLI for its current operating instructions, so it was not exposed as a newly integrated skill.
- **DEFERRED** Quota AXI’s official package source requires Node `>=22.19`; no isolated compatible runtime was established. Nothing was installed.
- **NOT TESTED** Antigravity IDE Customizations panel and live skill picker; the native UI host was unavailable. **BLOCKED** Codex CLI prompt-input discovery because CLI home resolution fails.
- Historical target strings remain only in wrapper/junction backup metadata under `audit/task-backup-20261223-164659/`; they are intentional rollback records, not active references.

Official references: [Codex skills](https://developers.openai.com/codex/skills/), [Antigravity skills](https://antigravity.google/docs/skills/), [Antigravity customization discovery](https://antigravity.google/docs/customization-discovery/), [Lavish AXI](https://github.com/kunchenguid/lavish-axi), [Quota AXI](https://github.com/kunchenguid/quota-axi), [Treehouse](https://github.com/kunchenguid/treehouse), [No Mistakes](https://github.com/kunchenguid/no-mistakes).
