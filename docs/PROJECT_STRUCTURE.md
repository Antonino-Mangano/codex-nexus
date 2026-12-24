# Codex Nexus — Project Structure

> **Definition of the repository organization and code structure.**

**Version:** 2.0
**Status:** Living Document
**Last Updated:** 2026-12-24

---

# 1. Purpose

This document defines the organization of the Codex Nexus repository and its Python codebase.

The project structure is designed to support:

- Long-term maintainability.
- Clear separation of responsibilities.
- Modular and reusable components.
- Independent subsystem development.
- Automated testing.
- Plugin-based expansion.
- Future collaboration.

The structure reflects the architectural principles defined in:

- `VISION.md`
- `ARCHITECTURE.md`
- `SYSTEM_OVERVIEW.md`
- `THE_CODEX.md`
- Architecture Decision Records (ADRs).

This document describes both the current implementation and the intended direction of future development.

---

# 2. Repository Structure

The repository is organized around the following main areas:

```text
codex-nexus/
│
├── src/
│   └── codex_nexus/
│
├── tests/
│
├── docs/
│   └── decisions/
│
├── examples/
├── tools/
│
├── pyproject.toml
├── README.md
├── LICENSE
├── CONTRIBUTING.md
└── THE_CODEX.md
```

Some directories and files may be introduced as development progresses.

The repository structure should evolve according to actual implementation requirements rather than anticipated complexity.

---

# 3. Python Package Structure

The application code resides inside:

```text
src/codex_nexus/
```

The `codex_nexus` package contains the main application and its architectural subsystems.

## 3.1 Current Source Tree

The current implementation is organized as follows:

```text
src/codex_nexus/
│
├── __init__.py
├── __main__.py
│
├── ai/
│   └── __init__.py
│
├── config/
│   └── __init__.py
│
├── core/
│   └── application.py
│
├── interfaces/
│   └── storage.py
│
├── knowledge/
│   └── service.py
│
├── models/
│   └── knowledge_item.py
│
├── plugins/
│   └── __init__.py
│
├── shared/
│   └── __init__.py
│
└── storage/
    ├── __init__.py
    └── json_storage.py
```

This represents the current implementation, not the complete future architecture.

Some packages currently contain only their initialization files and will receive functionality when the corresponding features are developed.

---

# 4. Main Package Responsibilities

## 4.1 Core

Location:

`src/codex_nexus/core/`

Purpose:

Contains the fundamental application services and lifecycle management.

Responsibilities include:

- Application initialization.
- Coordination of application components.
- Core application services.
- Dependency management between major components.

The core should remain lightweight and should not absorb responsibilities belonging to independent subsystems.

Current implementation:

- `application.py`

## 4.2 Knowledge Engine

Location:

`src/codex_nexus/knowledge/`

Purpose:

Contains the independent knowledge-management subsystem.

Responsibilities include:

- Knowledge ingestion and processing.
- Knowledge organization.
- Metadata management.
- Indexing and retrieval.
- Search functionality.
- Knowledge relationships.
- Provenance and source tracking.
- Knowledge export and interoperability.

The Knowledge Engine must remain independent of Nexa, AI providers, and the user interface.

It should expose well-defined interfaces that allow other applications to reuse its functionality without requiring the complete Codex Nexus platform.

Current implementation:

- `service.py`

The current service provides basic knowledge-item operations. Additional capabilities will be introduced progressively.

## 4.3 Models

Location:

`src/codex_nexus/models/`

Purpose:

Contains the data models used throughout the application.

Responsibilities include:

- Knowledge item definitions.
- Data structures.
- Model validation.
- Shared domain representations.

Models should describe the data they represent without unnecessarily depending on application-specific behaviour.

Current implementation:

- `knowledge_item.py`

## 4.4 Interfaces

Location:

`src/codex_nexus/interfaces/`

Purpose:

Contains abstract interfaces and contracts defining how components communicate.

These are technical interfaces, not user-interface implementations.

Responsibilities include:

- Storage provider contracts.
- Component communication contracts.
- Replaceable provider abstractions.
- Future subsystem interfaces.

Interfaces should reduce unnecessary dependencies between implementations.

Current implementation:

- `storage.py`

## 4.5 Storage

Location:

`src/codex_nexus/storage/`

Purpose:

Contains storage implementations and related infrastructure.

Responsibilities include:

- Local storage.
- Data persistence.
- Serialization and deserialization.
- Future database providers.
- Future optional synchronization providers.

Storage implementations should remain replaceable through defined interfaces.

Current implementation:

- `json_storage.py`

The initial JSON implementation provides a simple foundation for local persistence.

## 4.6 AI

Location:

`src/codex_nexus/ai/`

Purpose:

Contains the infrastructure required to integrate intelligence capabilities.

Responsibilities may include:

- AI provider abstractions.
- Local model integration.
- Optional external AI providers.
- Model configuration.
- AI-related processing services.

AI infrastructure supplies intelligence capabilities but does not own Nexa's identity, permissions, memory, or operational logic.

The architecture follows the First Intelligence Architecture (FIA): local intelligence is the primary foundation, while external providers remain optional and replaceable.

Knowledge management must remain functional without AI.

## 4.7 Configuration

Location:

`src/codex_nexus/config/`

Purpose:

Contains application and subsystem configuration.

Responsibilities may include:

- Application settings.
- Storage configuration.
- Provider configuration.
- Plugin configuration.
- User preferences.

Configuration should remain separate from application logic.

## 4.8 Plugins

Location:

`src/codex_nexus/plugins/`

Purpose:

Provides the foundation for extending Codex Nexus through modular integrations.

Potential extension types include:

- Importers and exporters.
- Storage providers.
- AI providers.
- Search extensions.
- External knowledge sources.
- Third-party integrations.

Plugins must operate through defined interfaces and respect platform security and permission boundaries.

## 4.9 Shared

Location:

`src/codex_nexus/shared/`

Purpose:

Contains genuinely reusable functionality shared by multiple components.

Examples may include:

- Common utilities.
- Shared constants.
- Common exceptions.
- Cross-component helpers.

This package should not become a general container for unrelated functionality.

## 4.10 Nexa Agent

Nexa is a major architectural subsystem defined by the Nexa Agent Architecture (ADR-0007).

Its future implementation will require dedicated components for:

- Agent lifecycle and coordination.
- Request interpretation.
- Reasoning and planning.
- Memory management.
- Tool and plugin interaction.
- Knowledge Intelligence coordination.
- Permission-aware operations.

The exact package organization will be determined when implementation begins.

Nexa should not be artificially introduced into the source tree before its responsibilities and interfaces are ready.

---

# 5. Knowledge Intelligence (KI)

Knowledge Intelligence is a capability applied across the system rather than an independent Python package.

It may combine:

- AI models.
- Semantic processing.
- Specialized algorithms.
- Rules and deterministic operations.
- Classification and pattern recognition.
- Reasoning and information synthesis.

Nexa coordinates and applies Knowledge Intelligence.

The Knowledge Engine remains independent and provides its fundamental services without requiring KI.

The implementation should preserve this distinction as the codebase evolves.

---

# 6. Security and Permissions

Security and permission enforcement are platform responsibilities.

Their implementation may eventually introduce dedicated components for:

- User authorization.
- Access control.
- Operation permissions.
- External service authorization.
- Audit and operation tracking.
- Secure configuration.

These responsibilities should not be delegated exclusively to Nexa, AI models, or external providers.

The implementation should grow according to actual security requirements.

---

# 7. Tests

Location:

`tests/`

Purpose:

Contains automated tests that verify the correctness and reliability of the application.

Testing should cover:

- Unit tests.
- Integration tests.
- Storage providers.
- Knowledge Engine operations.
- Application initialization.
- Plugin integrations.
- Future Nexa and AI functionality.

Tests should be organized according to the components and features they verify.

New functionality should be accompanied by appropriate tests.

---

# 8. Documentation

Location:

`docs/`

Purpose:

Contains project documentation and architectural references.

The documentation includes:

- Architecture.
- System overview.
- Project structure.
- Development guides.
- Roadmap.
- Architecture Decision Records.

Architecture Decision Records are located in:

`docs/decisions/`

Important architectural changes should be documented through updated documentation and new ADRs when necessary.

---

# 9. Structural Design Principles

The project structure follows these principles.

## Separation of Responsibilities

Every package and subsystem should have a clearly defined responsibility.

## Modularity

Components should communicate through defined interfaces and remain replaceable wherever practical.

## Independence

The Knowledge Engine must operate independently of Nexa and AI.

Nexa must not own or bypass the Knowledge Engine's storage and security boundaries.

## Reusability

Subsystems should be designed so that their functionality can be reused without unnecessary dependencies on the complete application.

## Minimal Core

The application core should remain lightweight.

Responsibilities should belong to their appropriate subsystems rather than accumulating in the core.

## User Ownership

The structure must support data portability, privacy, transparency, and user control in accordance with KwO-iD.

## First Intelligence Architecture

AI infrastructure must support local intelligence as the primary foundation, with external providers remaining optional.

## Documentation and Testing

Architectural decisions, structural changes, and new functionality should be documented and tested appropriately.

---

# 10. Future Evolution

The project structure is expected to evolve as Codex Nexus develops.

New packages and directories should be introduced when justified by actual implementation requirements.

The architecture should remain modular without creating unnecessary layers, abstractions, or independent services.

Changes affecting subsystem responsibilities or architectural boundaries should be documented through the appropriate Architecture Decision Records.

The current implementation and the future architectural vision must remain distinguishable throughout development.

---

**Codex Nexus**

*Where knowledge comes together.*
