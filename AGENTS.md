# Shared engineering instructions

Apply these rules to engineering work unless a repository instruction is stricter or the user explicitly directs otherwise.

- Inspect the requested scope and current state before editing. Preserve user changes and avoid unrelated repositories.
- Prefer small, coherent, maintainable changes. Follow the project’s established language, architecture, conventions, and dependency versions.
- Treat security as part of design: separate authentication from authorization, validate inputs at trust boundaries, minimize secret access, and avoid sensitive logs.
- Handle failures explicitly. Return actionable errors without leaking credentials or internal data. Use structured, proportionate logging.
- Add tests for meaningful behavior and failure cases. Run the narrowest relevant checks, then broader checks when the risk justifies cost. Report commands and actual results; never infer success.
- Keep docs aligned with implementation and distinguish implemented, tested, integrated, and externally accepted states.
- Inspect diffs before staging or committing. Never reset/clean user work, rewrite history, change remotes, or push/merge/publish without explicit authorization.
- Use one agent by default. Delegate only separable work with clear file ownership; avoid duplicate inspection and expensive loops.
- Minimize token use: reuse verified context, batch read-only inspection, and report evidence concisely.
- Ask before irreversible actions, credential/auth/config changes, live infrastructure changes, or any operation requiring elevated access.

See `instructions/` for standards and `workflow/` for the lifecycle. For Endpoint-Posture, also read `projects/Endpoint-Posture/AGENTS.md`.
