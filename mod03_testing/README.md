# Module 3: Resilient Code with Testing and Observability

**Duration:** 2 hours

## Outcome

Participants make the application dependable by testing its business rules and handling failures deliberately.

## Flow

### Failure-mode discovery — 15 minutes

- Feed the application missing files, empty files, malformed records, and unknown severity values.
- Observe where the application fails.
- Classify errors as input errors, domain errors, or programming errors.

### Exception handling and validation — 25 minutes

- Use `try`/`except` at external boundaries.
- Raise meaningful domain exceptions.
- Validate required fields and accepted values.
- Avoid broad exception handling that hides defects.

### Logging and diagnostics — 20 minutes

- Replace debugging `print()` statements with the `logging` module.
- Use log levels such as `DEBUG`, `INFO`, `WARNING`, and `ERROR`.
- Add contextual information to diagnostic messages.

### Testing fundamentals with `pytest` — 30 minutes

- Test pure analysis functions first.
- Use fixtures for representative incident data.
- Test normal, empty, boundary, and invalid cases.
- Introduce assertions that express business rules.

### Parametrization and test-driven refinement — 20 minutes

- Use `@pytest.mark.parametrize`.
- Add tests for multiple severity and filtering scenarios.
- Make one failing test pass at a time.
- Discuss test naming and test readability.

### Debugging and quality challenge — 10 minutes

- Investigate a seeded defect.
- Use a debugger, traceback, logging, or targeted test execution.
- Run the complete test suite before moving forward.

## Key Concepts

- **Pytest:** `pytest`, fixtures, parametrization
- **Logging:** `import logging`
- **Exception handling:** `try`/`except`/`raise`
- **Validation:** Required fields, accepted values

## Deliverables

- Test suite with fixtures and parametrized tests.
- Structured logging implementation.
- Robust exception handling.

## Links

- [Back to Main README](../README.md)
- [Detailed Agenda](../detailed_agenda.md)
- [Previous Module: Modular Design](../mod02_modular/README.md)
- [Next Module: Productizing](../mod04_prod/README.md)