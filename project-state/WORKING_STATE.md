# PML Working State

> Status: Active working record. This file records the current evidence boundary and immediate work focus. It is not an approved system architecture or data schema.

## Repository and branch

- Repository: `prasong-me/Portable-Memory-Ledger`
- Working branch: `work/evidence-first-foundation-20261207`
- Planning baseline: `planning/master-roadmap`
- Protected scope: do not modify `main`, merge, deploy, or provision external resources as part of this work.

## Governing principles

The owner-provided 15 operating principles are recorded verbatim in [project-state/15_PRINCIPLES.md](./15_PRINCIPLES.md). They govern subsequent design and implementation decisions. Recording them does not imply implementation or verification.

## Current objective

Establish a reliable, retrievable way to preserve working knowledge and project context before defining or implementing the PML system structure.

The immediate priority is to determine what information must be stored, how it is represented, and how it can be read back with its source and status intact.

## Confirmed working constraints

1. Do not invent missing project facts, requirements, schemas, lifecycle labels, or implementation status.
2. Do not treat a fluent explanation, generated plan, or assistant self-report as evidence that work was performed.
3. A stored item must be retrievable and inspectable; if it cannot be read back, it is not verified as successfully stored.
4. Keep source evidence distinct from interpretation, inference, proposal, and unverified information.
5. Preserve unfinished topics and their status; switching topics does not close or cancel earlier work.
6. Do not finalize the memory-storage format or downstream system architecture before the required information and retrieval behavior are understood.
7. Keep repository changes scoped and reversible. No merge to `main` without explicit authorization.

## Current understanding from owner discussions

- The intended system is a portable memory and execution ledger for continuity across AI sessions, models, and providers.
- The owner is concerned that language generation is being mistaken for actual execution. Speaking fluently about a task is not proof that the task was carried out.
- Language processing, reasoning, persistent knowledge management, execution control, and verification must not be conflated.
- The owner has described a need for system components to react to relevant changes and share awareness of updated information. The exact event, dependency, and activation model remains to be elicited and verified; it is not specified here.
- The memory-storage format and the means of reading stored information back are not yet complete.

These statements are working context, not a complete requirements baseline.

## Explicitly unresolved

- Canonical unit(s) of stored working memory.
- Required fields and metadata for each stored unit.
- How raw input, normalized information, interpretation, decisions, and execution evidence are distinguished.
- How a stored item is located and read back reliably.
- How updates, corrections, versions, and history are represented.
- Which information requires a globally unique ID and how identity is assigned.
- How cross-topic and cross-project relationships are represented.
- Exact fixed lifecycle stages 0–7 and their transition rules.
- The concrete responsibilities and interfaces of the analysis, data-writer, and control/validation roles.
- The event/notification mechanism by which dependent components learn about changes.

No answers are implied by this list.

## Working evidence rules

For every future entry or deliverable, label its status as one of:

- **Observed** — directly supported by a user statement, repository artifact, tool result, or test output.
- **Inferred** — a reasoned interpretation that has not been confirmed by the owner.
- **Proposed** — a candidate design or action awaiting review or approval.
- **Unverified** — not yet checked or not retrievable with available evidence.

When practical, preserve the original source or a direct reference to it. Never upgrade an inference or proposal to an observed fact without new evidence.

## Immediate next work

Capture and reconcile the owner's existing requirements for the working-memory storage and retrieval format. Do not create database tables, production schemas, provider resources, or runtime modules until the required information and acceptance checks are known.

## Change log

- 2026-12-07: Created this evidence-first working-state record on an isolated work branch. It deliberately records current boundaries and unknowns without claiming that the PML architecture or storage format is complete.
