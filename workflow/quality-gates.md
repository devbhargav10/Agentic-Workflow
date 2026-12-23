# Quality gates

Scale checks to risk. At minimum: inspect status and diff; run the relevant tests/build/lint checks; inspect documentation and secret exposure; report exact results.

For API/data changes, check compatibility, validation, authorization, migrations, query behavior, and consumers. For security-sensitive changes, review trust boundaries and negative cases. For deployment changes, verify configuration contracts, health checks, permissions, observability, backup/recovery, and rollback.

Do not equate syntax/format validation with runtime acceptance. State whether evidence is unit, CI, integration, live, or deployment acceptance. Never push, merge, or publish as part of validation without explicit approval.
