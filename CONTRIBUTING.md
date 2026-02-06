# Contributing to tool-clean

Thank you for your interest in contributing to tool-clean.

Before submitting any contribution, please read this document carefully.
The project follows a strict design philosophy that must be respected.

---

## Core Principles

tool-clean is built around the following non-negotiable principles:

- Human control is always explicit
- No automatic or implicit system changes
- No autonomous decision-making
- Observation and declaration are separate from execution
- Auditability is mandatory for any mutating action

Any contribution that violates these principles will not be accepted.

---

## Scope of Contributions

Contributions are welcome in the following areas:

- Bug fixes
- Documentation improvements
- Code clarity and refactoring
- Platform-specific observation logic (read-only)
- CLI UX improvements (non-behavioral)

The following are **out of scope** for Base v2:

- Automatic application of configurations
- Background daemons or services
- Network communication or synchronization
- Centralized or federated control logic
- Policy engines or enforcement mechanisms

---

## Development Guidelines

- Follow the existing project structure
- Keep changes small and focused
- Avoid introducing hidden side effects
- Prefer explicit code over clever abstractions
- All CLI changes must remain predictable and reversible

---

## Submitting Changes

- Fork the repository
- Create a feature branch
- Write clear commit messages
- Open a pull request describing **what** changes and **why**

Pull requests may be closed if they do not align with the project goals.

---

## Code of Conduct

By participating in this project, you agree to interact respectfully and professionally.
Harassment or abusive behavior will not be tolerated.
