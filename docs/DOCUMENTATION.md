# Codex Nexus Documentation

## Overview

This document provides an overview of the Codex Nexus documentation structure.

The documentation describes the project's vision, architectural foundations, guiding principles, technical decisions, development process, and long-term direction.

It serves as a central reference for understanding the project and navigating its documentation.

---

# Documentation Structure

## Project Foundation

### Vision

**Location:**

`/docs/VISION.md`

Describes the long-term purpose, goals, philosophy, and ownership-first approach of Codex Nexus.

Introduces the KwO-iD principle, the independent Knowledge Engine, Nexa, and the First Intelligence Architecture (FIA).

---

### The Codex

**Location:**

`/THE_CODEX.md`

Defines the guiding principles and foundational philosophy of Codex Nexus.

Establishes the values that should influence architectural decisions, development practices, and the evolution of the project.

---

### README

**Location:**

`/README.md`

Provides the public introduction to the project, including:

- Project purpose and identity.
- Core principles.
- Current development status.
- Main capabilities and architectural direction.
- Installation and usage information as the project evolves.

---

### Contributing Guide

**Location:**

`/CONTRIBUTING.md`

Defines:

- Contribution workflow.
- Development principles.
- Architectural boundaries.
- Coding expectations.
- Testing practices.
- Pull Request guidelines.

---

### Documentation Guide

**Location:**

`/docs/DOCUMENTATION.md`

Provides an overview of the documentation structure and the relationships between its main documents.

---

# Architecture Documentation

## Architecture Overview

**Location:**

`/docs/ARCHITECTURE.md`

Describes the architectural foundations, subsystem responsibilities, and relationships within Codex Nexus.

Defines three main architectural subsystems:

1. Codex Nexus Platform.
2. Knowledge Engine.
3. Nexa Agent.

Also describes:

- Knowledge Intelligence (KI).
- First Intelligence Architecture (FIA).
- Storage architecture.
- Security and permissions.
- Plugins and integrations.
- Dependency and independence principles.

---

## System Overview

**Location:**

`/docs/SYSTEM_OVERVIEW.md`

Provides a system-level view of Codex Nexus.

Describes the knowledge workflow, information sources, subsystem interactions, knowledge discovery, and the relationship between the Knowledge Engine, Knowledge Intelligence, and Nexa.

---

## Project Structure

**Location:**

`/docs/PROJECT_STRUCTURE.md`

Defines the repository and Python package organization.

Describes:

- Source code structure.
- Core application responsibilities.
- Knowledge Engine organization.
- Storage and technical interfaces.
- AI infrastructure.
- Configuration and plugins.
- Nexa Agent architecture.
- Security and permissions.
- Testing structure.
- Potential future structural evolution.

---

# Development Roadmap

**Location:**

`/docs/ROADMAP.md`

Defines the project's development progression through six flexible milestones:

- Milestone 0 — Foundation.
- Milestone 1 — Knowledge Foundation.
- Milestone 2 — Knowledge Capabilities.
- Milestone 3 — User Platform.
- Milestone 4 — Nexa and FIA.
- Milestone 5 — Ecosystem Expansion.

The milestones describe development priorities rather than rigid release boundaries.

FIA remains a foundational architectural principle throughout development.

---

# Architecture Decision Records (ADR)

Architecture Decision Records document important technical and architectural decisions.

**Location:**

`/docs/decisions/ADR-*.md`

Current decisions:

---

## ADR-0001: GitHub Repository Setup

Defines the initial repository structure, project organization, and foundation for collaborative development.

---

## ADR-0002: Nexa Identity

Defines the conceptual identity and original purpose of Nexa within the Codex Nexus ecosystem.

---

## ADR-0003: Technology Stack

Defines the principles and considerations for selecting the technologies used by Codex Nexus.

---

## ADR-0004: Storage Philosophy

Defines the storage principles of Codex Nexus, focusing on user ownership, flexibility, and long-term data accessibility.

---

## ADR-0005: Modular Plugin Architecture

Defines the modular plugin approach that allows Codex Nexus to support future extensions and integrations.

---

## ADR-0006: AI Integration Architecture

Defines the provider-based AI integration approach, supporting local, self-hosted, and external AI implementations while maintaining modularity, privacy, and provider independence.

---

## ADR-0007: Nexa Agent Architecture — First Intelligence Architecture (FIA)

Defines Nexa's evolution into an autonomous knowledge agent and establishes local AI as its permanent primary intelligence foundation.

External AI services and online intelligence sources remain optional supplements rather than mandatory dependencies.

The decision also establishes principles for Nexa's identity, memory, permissions, knowledge accumulation, and progressive autonomy.

---

# Architectural Terminology

The following terms describe distinct concepts within Codex Nexus:

- **KwO-iD:** Knowledge without Ownership is Dependency. The foundational ownership principle.
- **FIA:** First Intelligence Architecture. The architecture governing Nexa's intelligence foundation.
- **KI:** Knowledge Intelligence. Intelligence applied to knowledge.
- **Knowledge Engine:** The independent subsystem responsible for managing, organizing, connecting, and retrieving knowledge.
- **Nexa:** The intelligent agent coordinating and applying Knowledge Intelligence.
- **Codex Nexus Platform:** The environment providing application services, security, permissions, and subsystem coordination.

These concepts are complementary but should not be treated as interchangeable components.

---

# Development Philosophy

Codex Nexus documentation follows these principles:

- Architectural decisions should be documented and traceable.
- Documentation should reflect accepted decisions and actual implementation status.
- Architecture should remain understandable and modular.
- Subsystem responsibilities and boundaries should remain clear.
- User ownership, privacy, and independence should guide development.
- Long-term maintainability is preferred over unnecessary complexity.
- Documentation should evolve alongside the project.

---

**Codex Nexus**

*Where knowledge comes together.*
