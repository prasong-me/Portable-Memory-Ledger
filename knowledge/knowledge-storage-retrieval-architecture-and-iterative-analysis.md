# Knowledge Storage & Retrieval Architecture — Separated Context System

- Repository: prasong-me/Portable-Memory-Ledger
- Branch: main
- Directory: knowledge/
- Record type: synthesized architecture analysis
- Source: ChatGPT conversation on 2026-12-18
- Status: ANALYSIS EXECUTED; implementation and runtime verification NOT CLAIMED
- Governing method: Multi-Tab Iterative Analysis Loop

## 1. Purpose and architectural principle

Design knowledge storage and knowledge retrieval as two distinct but cooperating subsystems. Each data class has a defined responsibility and source-of-truth boundary. Retrieval reconstructs a usable context from multiple records without confusing historical statements, source material, synthesized analysis, evidence, and live state.

The complete lifecycle is:

Information Intake → Classification → Separated Storage → Indexing & Relationships → Retrieval → Context Reconstruction → Iterative Analysis → Execution → Evidence & Verification → Knowledge Update → Separated Storage.

The system is a continuous feedback loop. New work consumes prior verified knowledge; current work produces new records and evidence for future work.

## 2. Storage domains (S1–S8)

| ID | Domain | Responsibility | Data boundary |
|---|---|---|---|
| S1 | Memory Index | Navigation, operating context, source map | Index only; not a replacement for source records |
| S2 | Original Knowledge | Durable source knowledge and technical detail | Preserve source material separately from analysis |
| S3 | Active Task | Current task identity, status, progress, next action | Current work state |
| S4 | Work Order | User instruction, goal, scope, constraints, acceptance criteria | Authoritative task intent |
| S5 | Process Log | Append-only history of inputs, decisions, dependencies, actions, tool results, errors, writes | Historical execution record |
| S6 | Evidence Ledger | Read-back, test results, verification artifacts and proof | Evidence, not narrative assertion |
| S7 | Live State | Current state observed from connected systems | Time-sensitive observation |
| S8 | Context Relationships | Stable IDs and links among records | Record ID, Source ID, Parent ID, Task ID, timestamp, version, status, dependency, reference |

Do not collapse these domains. A Process Log entry saying an action succeeded is not equivalent to Evidence Ledger proof or a live-state check.

## 3. Storage pipeline

1. Information Intake — receive source material, user instruction, event, tool result, or observation.
2. Classification — distinguish knowledge, task, work order, process event, evidence, live state, and analysis.
3. Source Identification / Provenance — record who or what supplied the information and when.
4. Data Separation — route each record to its correct domain; retain original source separately from synthesized analysis.
5. Metadata & Relationships — assign stable IDs, timestamps, versions, status, parent/child links, task links, dependencies, and references.
6. Persistence — write to the designated durable store.
7. Read-back — retrieve the written record from the store.
8. Verification — compare read-back content and metadata with intended input; do not claim success without evidence.

Use append-only history for process/evidence records. Do not silently overwrite source documents, historical evidence, or prior decisions. Corrections should create a new linked record with provenance.

## 4. Retrieval domains (R1–R10)

| ID | Stage | Responsibility |
|---|---|---|
| R1 | Query Classification | Determine requested information type and task intent |
| R2 | Source Routing | Select the authoritative source for each requested fact |
| R3 | Index Lookup | Locate records and references through Memory Index |
| R4 | Record Retrieval | Read original records, not merely index summaries |
| R5 | Relationship Resolution | Follow IDs, parent/child links, dependencies, and related tasks |
| R6 | Version Resolution | Identify applicable version and preserve history |
| R7 | Freshness Check | Determine whether data is current enough for the question |
| R8 | Evidence Validation | Check supporting proof and its scope |
| R9 | Context Reconstruction | Assemble relevant facts, constraints, task state, and unresolved items |
| R10 | Context Delivery | Supply reconstructed context to analysis or execution with provenance and status |

Retrieval pipeline:

Query → Classification → Source Routing → Index Lookup → Original Record Retrieval → Relationship Resolution → Version Resolution → Freshness Check → Evidence Validation → Context Reconstruction → Context Delivery.

## 5. Source routing rules

- General operating context: Memory Index.
- Detailed technical claims: relevant Original Knowledge source.
- Current task: Active Task plus its Work Order.
- Historical actions and decisions: Process Log, commits, or dated records.
- Proof that an action passed: Evidence Ledger and appropriate read-back.
- Current operational state: live connected system inspection.
- If sources conflict, expose the conflict and leave it unresolved until checked.
- If no source supports a claim, mark UNKNOWN; if a specific check is prevented by missing access, permission, dependency, or evidence, mark that step BLOCKED.
- Distinguish OBSERVED from DECLARED and historical state from current state.

## 6. Failure modes and controls

### Storage-side risks
- Stale or incorrect index references → validate references and versions.
- Duplicate records → define canonical source and stable IDs.
- Missing IDs or relationships → require identifiers and dependency links.
- Missing version/timestamp → record version and event time.
- Partial or failed writes → read-back and integrity verification.
- Overwritten history → append-only logs and linked corrections.
- Source and analysis mixed together → separate source records from derived analysis.
- Evidence confused with narrative → dedicated Evidence Ledger.

### Retrieval-side risks
- Wrong query classification → validate intent and required record types.
- Index-only retrieval → follow references to original records.
- Partial retrieval → completeness check against task requirements.
- Stale context → freshness and version checks.
- Missing dependencies → relationship resolution.
- Conflicting sources → conflict detection and explicit unresolved status.
- Unsupported conclusions → evidence validation and UNKNOWN/BLOCKED.
- Context truncation → prioritize task-critical facts and preserve source references.
- Retrieval without provenance → include source IDs and timestamps.

### Cross-system risks
A correct record can still produce an incorrect answer if its time, version, relationship, or evidentiary scope is misinterpreted. Incorrect synthesized output can become persistent bad knowledge and be reused by later tasks. Therefore validation is required both before use and after writes.

## 7. Failure propagation loop

A broken reference or stale record can lead to incorrect context reconstruction, incorrect execution, misleading process history, and repeated incorrect future retrieval. Prevent this with provenance, relationship validation, freshness checks, evidence validation, append-only history, and post-write read-back.

## 8. GitHub outage / primary-source unavailability

ChatGPT may continue responding with current-chat context and whatever memory/context services remain available, but loss of GitHub connectivity means the latest repository records cannot be verified through that channel. Do not represent cached or remembered information as current.

Suggested operational states:
- PRIMARY_AVAILABLE — primary source can be read.
- FALLBACK_ACTIVE — an actually available fallback source is being used.
- STALE_CONTEXT — fallback data may be outdated.
- RECOVERING — primary access and reconciliation are being restored.
- RECONCILED — records have been compared and reconciled with the primary source.

Fallback must be evidence-bounded. ChatGPT Memory or chat history is not automatically a complete persistent database backup. Do not claim a local database, persistent runtime, or durable backup exists unless an actual tool and read-back prove it.

## 9. Integrated architecture

Six cooperating subsystems:

1. Knowledge Intake.
2. Classification & Provenance.
3. Separated Storage.
4. Retrieval & Routing.
5. Context Reconstruction.
6. Evidence & Knowledge Update.

The sixth subsystem feeds new verified knowledge back into Separated Storage, preserving originals and updating indexes/relationships where appropriate.

## 10. Multi-Tab Iterative Analysis Loop applied to this architecture

This analysis follows the user's governing method:
1. Initial analysis of the source concepts and data domains.
2. Separate critical analysis of storage weaknesses.
3. Separate critical analysis of retrieval weaknesses.
4. Synthesis of both sides and cross-system failure paths.
5. New architecture proposal combining the findings.
6. Further review against GitHub outage and continuity failure scenarios.
7. Verification of design claims versus implementation evidence.

The number of analysis rounds may scale with complexity, but the critique, synthesis, and verification stages must not be skipped. In actual execution, use separate tabs only when the interface supports them; otherwise maintain clearly separated analysis passes/contexts. Never claim a real tab was opened when it was not.

## 11. Verification matrix

| Area | Design conclusion | Actual implementation status |
|---|---|---|
| Domain separation | Defined S1–S8 | NOT VERIFIED |
| Retrieval pipeline | Defined R1–R10 | NOT VERIFIED |
| Stable IDs and relationships | Required by design | Schema not inspected here |
| Version and freshness handling | Required by design | NOT VERIFIED |
| Read-back and evidence validation | Required by design | NOT VERIFIED |
| GitHub outage fallback | States and boundaries defined | NOT VERIFIED |
| Cross-chat continuity | Retrieval protocol defined conceptually | Runtime behavior not proven by this analysis |
| Continuous feedback loop | Defined | Runtime behavior not proven |

This document records a synthesized design analysis, not a claim that the architecture has been implemented, deployed, or passed tests.

## 12. Acceptance rules

- Keep source material separate from synthesized analysis.
- Keep Purposes separate from Capabilities where module specifications are created.
- Keep node specifications separated into purpose/function, inputs, outputs, connections, state, and failure boundaries.
- Maintain append-only Process Log and Evidence Ledger.
- No proof means not accepted.
- EXECUTED is not VERIFIED.
- Read back every persistent write and verify it.
- Never fabricate tools, tabs, backups, live status, or repository state.
- Preserve the user's existing seven source files unchanged.
