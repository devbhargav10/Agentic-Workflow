# Quick change workflow

Use for a small, isolated bug fix, narrow refactor, or low-risk documentation/configuration change. If investigation reveals broader impact, switch to [feature delivery](feature-delivery.md).

1. **Confirm scope:** state the expected and actual behavior and define a narrow acceptance criterion.
2. **Inspect:** read applicable instructions, Git status/diff, target code, callers, and nearby tests.
3. **Reproduce:** establish a failing test or minimal deterministic reproduction when practical.
4. **Fix:** change the smallest relevant surface; avoid opportunistic cleanup and new dependencies.
5. **Test:** add or update a regression assertion and run the focused test plus proportionate checks.
6. **Review:** inspect the complete diff for unintended changes, security, compatibility, and secrets.
7. **Report:** list changed files, exact checks/results, and remaining limitations.

Do not skip inspection because the change appears trivial. Do not run full repository suites by habit when a targeted check gives sufficient evidence. Do not commit/push/merge without authorization.
