<!--
Sync Impact Report
==================
Version change: N/A → 1.0.0 (initial creation)

Modified principles: N/A (all new)
Added sections:
  - Core Principles (5 principles)
  - Technology Constraints section
  - Phase Governance section
  - Quality Principles section
  - Development Workflow section
  - Governance section with amendment procedures

Removed sections: N/A

Templates requiring updates:
  - .specify/templates/plan-template.md ✅ No changes needed (references constitution)
  - .specify/templates/spec-template.md ✅ No changes needed (already aligned)
  - .specify/templates/tasks-template.md ✅ No changes needed (already aligned)

Follow-up TODOs: None
-->

# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (MANDATORY)

All development work MUST follow the prescribed workflow:
- Constitution → Specs → Plan → Tasks → Implement

No agent or human contributor MAY write code without:
1. An approved feature specification (`specs/<feature>/spec.md`)
2. An approved implementation plan (`specs/<feature>/plan.md`)
3. Approved implementation tasks (`specs/<feature>/tasks.md`)

**Rationale**: Spec-driven development ensures clarity, traceability, and prevents scope creep. Every line of code traces back to an approved requirement.

### II. Agent Behavior Rules

The following rules apply to all AI agents contributing to this project:

- **No manual coding by humans**: All code changes MUST originate from approved tasks executed by AI agents
- **No feature invention**: Agents MUST NOT introduce functionality not specified in approved specs
- **No deviation from approved specifications**: Implementation MUST match specifications exactly
- **Refinement at spec level**: Any needed changes MUST be made by updating specs, not by coding around them

**Rationale**: This ensures human intent is preserved through the development process and prevents autonomous drift.

### III. Phase Governance

The Evolution of Todo project progresses through five distinct phases:

- **Phase I**: In-memory CLI todo list (no persistence)
- **Phase II**: Local file-based persistence
- **Phase III**: Multiple todo lists with categorization
- **Phase IV**: REST API with web client
- **Phase V**: Cloud-native deployment with database

**Rules**:
- Each phase is STRICTLY scoped by its specification
- Future-phase features MUST NOT leak into earlier phases
- Architecture may ONLY evolve through updated specs and plans
- A phase is complete ONLY when all its specifications are fully implemented

**Rationale**: Phased evolution enables incremental value delivery while maintaining architectural integrity.

### IV. Technology Constraints

This project operates under the following technology constraints:

- **Language**: Python for all backend code
- **AI Assistance**: Claude Code for agent-based development
- **Phase I Constraints**: No databases, no file I/O, no web/API concepts
- **Phase IV+ Constraints**: REST API introduction permitted; database introduction permitted
- **Phase V Constraints**: Cloud-native patterns permitted (containers, orchestration, managed services)

**Rationale**: Constrained technology choices reduce decision fatigue and ensure focused development.

### V. Quality Principles

All code and artifacts MUST adhere to these quality standards:

- **Clean Architecture**: Clear separation of concerns with distinct layers (models, services, interfaces)
- **Separation of Concerns**: Each component has a single, well-defined responsibility
- **Cloud-Native Readiness**: Components designed for containerization, scalability, and observability
- **Testability**: All functionality MUST be independently testable
- **Minimal Viable Implementation**: Start simple; add complexity only when required by specifications

**Rationale**: Quality principles ensure maintainability, scalability, and operational excellence across all phases.

## Development Workflow

### Workflow Enforcement

1. **Constitution**: This document governs all development
2. **Feature Request**: User describes desired functionality
3. **Specification**: Create `specs/<feature>/spec.md` via `/sp.specify`
4. **Planning**: Create `specs/<feature>/plan.md` via `/sp.plan`
5. **Tasking**: Create `specs/<feature>/tasks.md` via `/sp.tasks`
6. **Implementation**: Execute tasks via `/sp.implement`
7. **Review**: Verify against specifications

### Compliance Verification

All contributions MUST be verified against:
- Feature specifications for functional correctness
- This constitution for process compliance
- Quality principles for code standards

## Governance

### Amendment Procedure

Constitution amendments require:
1. Documentation of the proposed change
2. Rationale explaining why the change is necessary
3. Impact assessment on existing and future work
4. Version increment according to semantic versioning rules:
   - **MAJOR**: Backward-incompatible governance changes
   - **MINOR**: New principles or materially expanded guidance
   - **PATCH**: Clarifications, wording fixes, non-semantic refinements
5. Update to the `Last Amended` date

### Compliance Review

All PRs and reviews MUST verify:
- Constitution compliance
- Specification alignment
- Quality principle adherence

### Supremacy

This constitution SUPERSEDES all other practices, guidelines, and conventions in this project. When conflicts arise, this document takes precedence.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28
