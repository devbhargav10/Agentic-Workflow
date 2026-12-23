# Agent operating rules

These instructions govern work performed with this repository. Follow stricter project instructions when they apply.

## Before work
- Restate the requested outcome and identify acceptance criteria, scope, and constraints.
- Read the relevant project instructions and inspect branch, status, staged/unstaged changes, and the target files.
- Establish behavior from source, tests, and configuration; treat documentation and plans as claims to verify.
- Identify affected interfaces, dependencies, trust boundaries, and compatibility requirements.

## During work
- Prefer the smallest coherent change that solves the requested problem.
- Follow existing architecture, naming, supported runtime versions, and repository conventions.
- Keep reusable guidance separate from project-specific context.
- Validate inputs at trust boundaries; separate authentication from authorization.
- Handle errors explicitly and avoid exposing credentials, personal data, or internal details.
- Add meaningful tests for changed behavior and important failure cases.
- Update the authoritative documentation when behavior, interfaces, setup, or operations change.
- Delegate only genuinely independent tasks with explicit, non-overlapping ownership. Use one primary agent by default.

## Git and safety
- Preserve all existing staged, unstaged, and untracked user work.
- Never run `git reset --hard` or `git clean`; never rewrite history, force-push, or change remotes.
- Inspect the complete diff for scope, generated files, and secrets before delivery.
- Do not commit, push, merge, publish, modify protected branches, or change live infrastructure unless explicitly authorized.
- Ask before irreversible actions, credential/auth/config changes, elevated access, or production-impacting operations.

## Evidence and reporting
- Run the narrowest relevant checks first; broaden them according to risk.
- Report exact commands and observed results. Do not infer success from configuration or package version output.
- Distinguish implemented, locally tested, CI-validated, integration-tested, and live/deployment-accepted states.
- State blockers and unverified assumptions clearly.

## Reference material
- [Engineering standards](instructions/)
- [Development process](workflow/development-process.md)
- [Quality gates](workflow/quality-gates.md)
- [Skill catalogue](skills/README.md)
- [Project-specific guidance](projects/)
