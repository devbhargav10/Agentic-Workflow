# Git workflow

- Inspect branch, status, diff, and relevant history before work. Preserve all staged, unstaged, and untracked user data.
- Use a scoped feature branch for substantial work when the repository permits it. Do not modify/recycle dirty worktrees.
- Never run `git reset --hard` or `git clean`; never force-push, rewrite history, change remotes, or bypass branch protection.
- Review diffs and check for secrets/generated artifacts before staging. Use descriptive commits only when authorized.
- Do not push, create/update PRs, merge, or publish without explicit user approval.
- Before a proposed push, report branch, destination, changed files, summary, test results, limitations, and commit message, then wait for approval.
- For parallel work, assign separate worktrees and disjoint ownership; verify status before integration. No branch/worktree is disposable merely because a PR merged.
