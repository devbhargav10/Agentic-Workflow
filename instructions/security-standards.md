# Security standards

- Model assets, actors, trust boundaries, data flows, and abuse cases before high-impact changes.
- Enforce authentication and authorization independently; validate tenant, resource, and action scope on every protected operation.
- Keep secrets out of source, job payloads, command arguments, logs, test fixtures, and reports. Use approved secret stores and least-privilege identities.
- Validate and constrain untrusted input; use parameterized database access and safe output encoding. Apply timeouts and bounded resource use.
- Minimize data collection and retention. Protect evidence and credentials at rest/in transit and record access where required.
- Review dependency provenance, versions, advisories, and transitive exposure before adding/upgrading packages.
- Restrict network ingress/egress and IAM permissions to demonstrated need. Review defaults, TLS, backups, and recovery paths.
- Security checks must not silently change production policy. Keep observation, analysis, and enforcement separate; any policy-changing or remediation action must be explicitly authorized, scoped, and audited.
- Report findings with evidence, impact, likelihood, and practical mitigation. Do not claim a scan or live acceptance that was not performed.
