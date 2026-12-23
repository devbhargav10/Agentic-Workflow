# Coding standards

- Match established project style, naming, layering, and supported runtime versions. Avoid speculative abstractions and dependencies.
- Keep functions focused; name concepts consistently; make state changes and side effects visible.
- Validate at boundaries and use types/constraints to make invalid states difficult to represent.
- Preserve API behavior unless a documented compatibility change is intended. Use deterministic ordering and explicit limits for collection APIs.
- Handle errors at the layer that can respond meaningfully; do not swallow exceptions or expose stack traces/secrets to clients.
- Log useful event context with stable identifiers, but exclude tokens, passwords, raw credentials, and unnecessary personal/device evidence.
- Prefer immutable values where practical. Avoid duplicated business rules and keep persistence, domain decisions, and presentation concerns distinct.
- Add comments for non-obvious rationale, not line-by-line narration. Update adjacent docs when behavior or operations change.
- Review the complete diff for scope, generated files, secrets, compatibility, and accidental formatting churn.
