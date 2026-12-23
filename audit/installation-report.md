# Installation and integration report

Phase C record, 2026-12-23.

## Existing tools retained
Treehouse, No Mistakes, and Lavish AXI were already installed. They were not reinstalled. No Mistakes was not initialized. Firstmate was not installed. Quota AXI was not installed because the observed Node 20.18.0 is below its published Node >=22.19 requirement and the exact npm artifact still requires review.

## Shared content
The shared workspace is the canonical source. Skill content is stored under `skills/`. Application discovery requires `~/.agents/skills` links or copies, after collision checks. No Codex or Antigravity wrapper was created automatically. Existing application configuration, MCP settings, PATH, environment variables, model, and authentication were not intentionally changed.

## Discovery status
See `validation-report.md`. Do not assume a skill is indexed by an application until the per-application test is recorded there. Discovery documentation has been verified; an active-session behavioral confirmation may require a later UI/CLI session.

## Third-party source caveat
No Mistakes has no skill in its installed npm package; any future skill addition must come from the official source and be reviewed. Lavish includes its skill locally, but its CLI package Node engine exceeds the current runtime. Avoid executing installers from remote scripts without reviewing their current contents.

## Phase C execution addendum (2026-12-23)

This addendum supersedes earlier pending/blocked statements above. The approved shared workspace was created. The eight skills are canonical here and all 16 NTFS junctions to the two official application discovery directories exist and resolve to canonical targets. A disposable junction test passed. Minimal Codex and Antigravity global AGENTS wrappers were created only after their official discovery paths were confirmed and found absent.

Codex wrapper content surfaced in the active conversation, consistent with instruction discovery. The standalone Codex CLI printed a no-home-directory warning; no clean `/skills` picker test was run. Antigravity's official IDE skill path exists and points to the correct sources, but the app's Customizations panel was not verified because native-app access was unavailable. Thus filesystem integration passed; runtime skill-picker verification remains blocked/not tested.

The exact required file inventory found 25/25 files. Eight skill manifests were checked: 8 matched folder names and had nonempty descriptions and frontmatter; 0 failures. All 16 junctions passed. Existing `.agents/skills` was enumerated first: the 16 existing skills remained and none conflicted with the new names. `codex --help`, `codex debug prompt-input --help`, and `agy --help` returned usage; these do not prove skill indexing.

Endpoint-Posture root `git status --short` was read once after the work. It showed the previously recorded dirty/untracked pagination state. No mutating Git command ran and no linked worktree, including `.worktrees/pr24-release`, was accessed. No project file was changed. Configuration files, MCP config, PATH, environment variables, model, and authentication were not targeted for modification; prior hashes were not available for byte-for-byte comparison.

Full Markdown lint, actual Codex/Antigravity skill-picker invocation, Treehouse disposable repository workflow, No Mistakes pipeline, Lavish commands beyond version, and Quota package/CLI were not tested. Quota AXI stays deferred because Node 20.18.0 is below the reported >=22.19 requirement and exact published artifact verification remains incomplete. Firstmate remains uninstalled.

## Additional verification evidence (2026-12-23)

- Markdown structural scan: 25 Markdown files scanned; 0 unpaired triple-backtick fences and 0 broken relative Markdown links. This is not a full Markdown style/lint pass.
- Required directory scan: 14 required directories present; 0 missing.
- Independent Codex CLI probe `codex debug prompt-input 'Summarize loaded instruction sources and skill names only. Do not read project files.'` was blocked before output with `Error: Could not find home directory` (and a PATH-alias warning). No `HOME`/profile environment variable was changed to work around it.
- CUA app inventory reported the native-app pipe unavailable and browser access host unavailable, so Antigravity IDE UI inspection could not run.

## Current integration and preservation addendum (2026-12-23)

- **PASS** Both wrappers were backed up and now point to `C:\Users\devbh\Downloads\DevBhargav-Agent-Engineering\AGENTS.md` and `projects\Endpoint-Posture\AGENTS.md`.
- **PASS** All 8 junctions in `C:\Users\devbh\.agents\skills` and all 8 in `C:\Users\devbh\.gemini\config\skills` are junctions to the matching new canonical skill directory. Every target and manifest resolves.
- **PASS** Existing skills were inspected before link repair; none of the eight names conflicted with the 16 user skill directories. No existing skill was overwritten.
- **PASS** Treehouse 1.1.0 returned exit code 0 in a disposable temporary Git repository; that repository was removed after verifying its exact path. No Mistakes 0.116.0 help, skill inventory, and embedded `no-mistakes` skill all worked without initialization.
- **DEFERRED** No new skill was added. Lavish AXI has an installed bundled skill but requires Node >=22; Quota AXI requires Node >=22.19. Firstmate was not installed or activated.
- **BLOCKED** Codex CLI discovery due missing-home resolution and unavailable Antigravity native UI host. Filesystem discovery wiring passes, but active pickers were not confirmed.
- **PRESERVATION** Node remains 20.18.0. No commands changed PATH, environment variables, model settings, authentication, Codex config, Antigravity config, MCP configuration, or project files. The project branch, HEAD, dirty/untracked state, and linked worktrees remained as at baseline.

Backup location: `audit/task-backup-20261223-164659/` (wrapper copies and prior junction target strings). The previous shared workspace was not deleted; it was already absent at task start.
