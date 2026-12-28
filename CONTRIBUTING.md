# Contributing

Thanks for helping improve Agentic Workflow. Contributions should make the workflow clearer, safer, and easier to apply across different repositories and coding-agent environments.

## Before changing anything

1. Read [AGENTS.md](AGENTS.md) and the relevant files under `instructions/` and `workflow/`.
2. Check whether the guidance already exists. Prefer improving one authoritative document over adding a duplicate.
3. Keep project-specific instructions under `projects/<project-name>/`; do not turn reusable skills into project-specific playbooks.
4. Keep examples tool-agnostic unless a tool-specific example is clearly labelled.

## Contribution standards

- Explain the problem and the intended outcome.
- Keep skill frontmatter and directory structure consistent with the existing catalogue.
- Include prerequisites, inputs, expected outputs, failure handling, and verification steps in new workflows.
- Make safety boundaries explicit for commands that can modify files, repositories, infrastructure, or production systems.
- Never include credentials, tokens, private customer data, or real infrastructure secrets.
- Distinguish suggested checks from checks actually executed.

## Validation

Run:

```powershell
python scripts/validate_repo.py
```

Also validate links and examples affected by your change. If a check cannot be run, say so in the pull request.

## Pull requests

Include the problem, summary of changes, validation performed, and any limitations. Keep pull requests focused and preserve unrelated work.
