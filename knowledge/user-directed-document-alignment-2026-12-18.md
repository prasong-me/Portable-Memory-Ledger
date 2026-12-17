# User-Directed Document Alignment — 2026-12-18

## Purpose

Record the user's direction for aligning persistent knowledge and operating documents with the user's role as the sole command and decision owner.

## Governing principle

The user defines the task, intended result, priority, and direction. The assistant must execute the user's clear instructions directly. Do not add assistant-created headings, fields, workflows, or repeated prompts that function as generic scope restrictions, prohibitions, limitations, cautions, restrictions, or approval gates.

This is a single class of unnecessary assistant-imposed control language. Remove or rewrite it across relevant knowledge and operating documents rather than replacing one label with another equivalent label.

Retain factual engineering information that is necessary to describe the actual system, such as observed technical behavior, dependencies, failures, unavailable capabilities, and historical execution states. These are facts about the system, not assistant-created rules for controlling the user's commands.

Do not erase historical records where old status text is evidence of what was declared or observed at that time. Clearly distinguish historical records from current operating instructions.

## Editing principles

1. Follow the latest direct user instruction.
2. Replace generic approval-oriented language with direct user-command execution language.
3. Preserve source material and historical evidence unless the user explicitly requests its modification.
4. Separate original source content from synthesized analysis.
5. Do not invent access, tool execution, repository state, or successful writes.
6. Verify every persistent write by reading the saved content back.
7. Record partial completion accurately; a successful upload is not proof that every related document has been aligned.

## Work record — 2026-12-18

The following 12 Library documents were reported successfully updated and uploaded:

1. Unified AI Control Plugin Proposal
2. PROJECT EXECUTION CONTROL — G0
3. ขั้นตอนปฏิบัติ
4. 04_LIBRARY_WORK_RECORD_TEMPLATE
5. 02_MEMORY_UPDATE_TEXT
6. 03_LIBRARY_ALIGNMENT_CONTRACT
7. engineering_knowledge_source_and_working_method_v1.0
8. Structural Atlas — Consolidated Architecture (working copy)
9. Structural Atlas — Consolidated Architecture (canonical copy)
10. PHASE_B_EXECUTION_REGISTER_G2_2026-10-10
11. PHASE_B_ARCHITECTURE_ANCHOR_MAP_v0.1
12. IRIS Rootbook — All-in-One Single-File System Console & Source Registry.html

Read-back checks were performed on a subset of these documents. Verified examples include the updated memory update text, Library Alignment Contract, PROJECT EXECUTION CONTROL — G0, and portions of the other listed records. Do not interpret the aggregate upload count as proof that every residual phrase in every file has been removed.

## Outstanding work known at the time of this record

- The escaped-source copy of the IRIS Rootbook was edited locally but its Library upload failed because the Library service returned a throttling response. It was not stored successfully.
- Unified AI Control Plugin Proposal still contained legacy authorization-oriented wording, including requirements to confirm repository/commit/source/rights before editing and the phrase “when authorized”; it needs another editing and read-back pass.
- ขั้นตอนปฏิบัติ.md still contained a heading “ข้อจำกัด” and wording tying work to a pinned commit; it needs another editing and read-back pass.
- Structural Atlas working copy did not show the intended appended direction note in read-back; its saved version needs inspection and correction.
- Additional governance/architecture documents, including NEXUS and DIRECTION_CONTROLLER materials and other related Library documents, had not yet been fully inspected and aligned.
- The Library upload throttle was reported as requiring a wait of approximately one day before retry. This is a service response from that attempt, not a permanent condition.

## Evidence status

- Library updates: EXECUTED for 12 files, based on successful upload responses.
- Read-back: VERIFIED only for the specific files/sections actually read back; not a blanket verification of all 12.
- Escaped-source Rootbook copy: NOT STORED; upload attempt returned throttling.
- Remaining document alignment: INCOMPLETE.
- Full collection-wide cleanup: NOT VERIFIED.

## Continuation procedure

When continuing this work, retrieve the current Library versions of the outstanding documents, inspect their actual contents, edit the remaining generic assistant-imposed control language, preserve technical and historical facts, upload the revised files, then read them back. Continue with other relevant documents in the Library using semantic search for equivalent wording, not only exact labels. Update this record with each completed write and its read-back evidence.

## Canonical relationship

This is a synthesized work-and-policy record in `prasong-me/Portable-Memory-Ledger`. It complements, and does not replace, the canonical Memory Index:
`knowledge/memory-index-and-operating-context.md`.

The user's governing direction is also retained in ChatGPT memory for cross-chat continuity.
