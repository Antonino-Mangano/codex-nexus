# Contributing to Codex Nexus

First of all, thank you for your interest in contributing to **Codex Nexus**.

Our goal is to build a modular, ownership-first, privacy-conscious platform that helps people organize, connect, understand, and discover knowledge while maintaining control over their data.

Every contribution—whether code, documentation, testing, design, bug reports, research, or ideas—is appreciated.

We welcome people who share our commitment to thoughtful engineering, transparency, and user freedom.

---

# Code of Conduct

Please be respectful, constructive, and collaborative.

We welcome contributors from all backgrounds and encourage open discussions based on mutual respect, technical merit, and a willingness to learn.

Criticism should focus on ideas and implementation, never on individuals.

---

# Project Philosophy

Before contributing, please become familiar with the principles described in `THE_CODEX.md`.

In particular, Codex Nexus follows the principle:

**KwO-iD — Knowledge without Ownership is Dependency.**

Contributions should strengthen the user's ability to control, access, manage, move, and preserve their knowledge.

We aim to avoid unnecessary dependencies on external services, providers, platforms, or technologies.

Local operation is preferred whenever practical, while external services remain optional and transparent.

---

# Development Principles

When contributing to Codex Nexus, please follow these principles:

* Keep the architecture modular and responsibilities clearly separated.
* Prefer readability over cleverness.
* Write clear, maintainable, and appropriately documented code.
* Respect user ownership, privacy, and security.
* Avoid unnecessary dependencies.
* Prefer defined interfaces over direct dependencies between subsystems.
* Preserve the independence of the Knowledge Engine.
* Keep AI providers replaceable.
* Respect user permissions and authorization boundaries.
* Consider long-term maintainability before introducing complexity.

Good architecture should make future development easier without overengineering the present.

---

# Architectural Boundaries

Codex Nexus is built around three cooperating but independent subsystems:

1. **Codex Nexus Platform** — Manages the application environment, storage, security, permissions, configuration, integrations, and user experience.
2. **Knowledge Engine** — Manages, organizes, indexes, connects, retrieves, and preserves knowledge independently of AI or Nexa.
3. **Nexa Agent** — Applies intelligence, coordinates operations, and assists users through authorized interfaces.

When contributing, please respect their boundaries.

### Knowledge Engine

The Knowledge Engine must remain usable without Nexa or AI.

It should not depend on a particular AI provider, user interface, or application-specific workflow.

### Knowledge Intelligence (KI)

Knowledge Intelligence is a capability applied to knowledge, not a separate application or agent.

It may use different technologies and approaches, including AI models, semantic analysis, rules, and specialized algorithms.

### Nexa and FIA

Nexa is the intelligent agent of Codex Nexus.

FIA (First Intelligence Architecture) establishes local AI as its permanent primary intelligence foundation. External AI services may supplement its capabilities but must remain optional and replaceable.

Contributions involving Nexa should preserve its identity, permissions, memory, and operational logic within Codex Nexus rather than making them dependent on external providers.

---

# Getting Started

1. Fork the repository.
2. Create a feature branch.

```text
git checkout -b feature/your-feature-name
```

3. Make your changes.
4. Test your changes.
5. Review your changes for consistency with the project architecture.
6. Commit using a meaningful commit message.
7. Push your branch.
8. Open a Pull Request.

For small documentation corrections, a focused Pull Request is perfectly welcome.

---

# Commit Messages

Please use descriptive commit messages that explain the purpose of the change.

Examples:

```text
Add document indexing engine

Improve search performance

Fix metadata parser

Update architecture documentation

Improve knowledge ownership controls
```

Avoid generic messages such as:

```text
Update

Fix

Changes
```

---

# Testing

Contributions should include appropriate tests whenever practical.

Please consider:

* Testing new functionality.
* Verifying existing functionality remains intact.
* Testing relevant edge cases.
* Checking error handling.
* Ensuring that changes do not bypass security or permission boundaries.

Tests should be clear, maintainable, and focused on observable behavior.

When introducing a new dependency or integration, consider its impact on privacy, portability, maintainability, and offline operation.

---

# Pull Requests

A good Pull Request should:

* Focus on a single feature, improvement, or fix.
* Include a clear description of the problem and solution.
* Explain significant architectural changes.
* Include relevant tests.
* Update documentation when necessary.
* Keep changes as small and focused as reasonably possible.

Contributors should be open to constructive feedback and revisions.

---

# Documentation and Architectural Decisions

Documentation is considered part of the product.

When introducing significant architectural or design changes:

* Update the relevant documentation.
* Keep documentation consistent with the actual implementation.
* Create or update an Architecture Decision Record (ADR) when appropriate.
* Explain important trade-offs and alternatives.

Accepted architectural decisions should be respected unless a new proposal provides a clear reason to reconsider them.

---

# Reporting Issues

When reporting a bug, please include:

* Description of the problem.
* Steps to reproduce.
* Expected behavior.
* Actual behavior.
* Operating system.
* Python version, if applicable.
* Relevant error messages or logs.

Feature requests should explain:

* The problem being solved.
* The proposed solution.
* Possible alternatives.
* Any relevant architectural or privacy implications.

---

# Coding Style

Current development follows these guidelines:

* Python best practices (PEP 8).
* Clear naming conventions.
* Small, reusable functions.
* Modular architecture.
* Type hints where appropriate.
* Meaningful error handling.
* Tests for relevant functionality.

Code should be easy to understand, test, and maintain.

---

# Contribution Philosophy

Codex Nexus is more than software.

It is a platform built on the belief that knowledge should remain under the user's control.

Every design and implementation decision should support:

* Ownership.
* Privacy.
* Transparency.
* Security.
* Modularity.
* Portability.
* Independence.
* Extensibility.
* Long-term maintainability.

We value thoughtful contributions over unnecessary complexity and meaningful improvements over the number of features added.

---

# Thank You

Thank you for helping build Codex Nexus.

Every contribution helps move the project toward a platform where people can organize, understand, and preserve their knowledge without surrendering ownership or freedom.

**Where knowledge comes together.**