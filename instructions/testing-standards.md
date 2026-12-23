# Testing standards

- Test observable behavior, important invariants, failure paths, authorization boundaries, and compatibility.
- Choose unit tests for isolated logic, integration tests for component contracts, and end-to-end tests for critical flows where infrastructure is available.
- Use realistic fixtures without secrets. Keep tests deterministic, isolated, and clear about external dependencies.
- Do not weaken assertions to obtain a green run. Diagnose failures as code, environment, external dependency, or flake and retain evidence.
- Run the smallest relevant test first; broaden to module/repository checks according to change risk. Record exact commands and counts/results.
- Distinguish mocked, unit, integration, live-system, and deployment acceptance evidence.
- Keep test setup and cleanup scoped to disposable resources. Never point destructive test setup at user data or live services.
- Coverage is a signal, not proof; prioritize meaningful assertions over percentage targets.
