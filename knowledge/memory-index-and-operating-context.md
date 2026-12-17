# Memory Index & Operating Context

- Repository: prasong-me/Portable-Memory-Ledger
- Branch: main
- Directory: knowledge/
- Purpose: durable index of the user's cross-conversation working context and operating rules.
- Status: USER-AUTHORIZED KNOWLEDGE RECORD
- Last updated: 2026-12-18

This file is the canonical location for the consolidated memory index. It is an index and operating-context record, not a replacement for the seven source documents listed below. Preserve those source documents unchanged unless the user explicitly requests edits.

## 1. Terminal / Shell Knowledge

### Scope
Symbols, shell syntax, command vocabulary, filesystem navigation, process inspection, environment variables, permissions, pipelines, redirection, quoting, and command composition.

### Essential symbols
- `{ }`, `( )`, `[ ]`, `< >`
- `/`, `\\`, `.`, `..`, `~`
- `|`, `>`, `>>`, `&&`, `||`, `&`
- `*`, `?`, `!`, `#`
- Single quotes, double quotes, command substitution, and variable expansion.

### Common commands
- Navigation/discovery: `pwd`, `ls`, `cd`, `find`
- Files/directories: `mkdir`, `touch`, `cat`, `cp`, `mv`
- Text/data: `grep`, `sed`, `awk`, `jq`
- Processes/system: `ps`, `kill`, `df`, `du`
- Permissions/tool discovery/integrity: `chmod`, `command -v`, `sha256sum`

### Never forget
- `>` overwrites; `>>` appends.
- Shell syntax varies; identify the active shell before relying on shell-specific syntax.
- Commands that write, delete, move, or change permissions affect real data.
- Verify the result after execution.

## 2. ChatGPT Library / Files Tools

### Eleven tools in the Files toolset
1. `files__list` — list files and folders.
2. `files__search` — semantic/content search.
3. `files__find` — locate exact text or patterns inside a known file.
4. `files__read` — read file contents or page/line ranges.
5. `files__materialize` — make an unmounted file available in the working runtime.
6. `files__manage_library` — create folders, upload, move, rename, or delete Library items.
7. `files__share` — share or revoke sharing for owned Library items.
8. `files__list_reference_images` — list saved reference images.
9. `files__create_reference_image` — save a reference image when explicitly authorized.
10. `files__update_reference_image` — update a saved reference image.
11. `files__delete_reference_image` — delete a saved reference image.

### Important parameter concepts
- Library scope is selected with `surface: "library"` or `scope.surfaces: ["library"]`, depending on the tool.
- `recursive` controls traversal into nested folders where supported.
- `include_folders` controls whether folder entries are included.
- `limit` / `top_k` controls result count.
- Sorting commonly uses `sort` and `sort_order`.
- Search queries are supplied in `search_query` as objects with a `q` field.
- File references returned by tools must be reused exactly.

### Cursor pagination
- A `cursor` is an opaque continuation token, not a file ID, folder path, port, or command.
- Use the exact `next_cursor` returned by the preceding response.
- Keep the other query parameters unchanged when requesting the next page.
- Continue only when a non-empty `next_cursor` is returned.
- Do not invent, decode for operational use, or modify a cursor.

### Never forget
- Use `files__search` for broad content questions; `files__find` is for exact text in a known file.
- Use `files__read` when the relevant file/range is known or search results are incomplete.
- Use `files__list` for metadata and folder browsing, not as a prerequisite to content search.
- A file card or Library reference does not prove a sandbox path.
- Do not invent download, restore, or other API capabilities that are not exposed by the available tool schema.
- Read back after writes and verify the resulting content.

## 3. Portable-Memory-Ledger Knowledge Set

Repository: `prasong-me/Portable-Memory-Ledger`, branch `main`, directory `knowledge/`.

Seven source files previously identified for sequential reading:
1. `ai-km-research-catalog.md` — AI knowledge-management research catalog and source landscape.
2. `ai-knowledge-web-app-architecture.md` — knowledge web application architecture.
3. `chatgpt-extension-builder-implementation-spec.md` — ChatGPT extension builder implementation specification.
4. `iris-token-free-html-execution-clients.md` — token-free HTML execution clients for IRIS.
5. `openai-chatgpt-runtime-knowledge-base.md` — OpenAI / ChatGPT runtime knowledge base.
6. `reader-window-02-source-register-evidence-quality-2026-12-15.md` — source register and evidence quality.
7. `research-window-01-cloudflare-openai-mcp-2026-12-15.md` — Cloudflare, OpenAI, and MCP research window.

### Coverage recorded from the prior reading
- AI Knowledge Management, RAG, model training, OpenAI API, MCP, and security research.
- Knowledge web application architecture, ingestion, retrieval, storage, backend, relationships, and knowledge graphs.
- ChatGPT Apps / Extensions, MCP server, code generation, build, test, packaging, installation tracking, and persistence/ingestion contracts.
- IRIS token-free HTML clients, on-demand execution, runtime boundaries, and Cloudflare Workers.
- OpenAI API, Responses API, Agents SDK, Code Interpreter, MCP, and extension lifecycle.
- Source registers, evidence quality, facts, engineering inferences, and unknowns.
- Cloudflare Workers / Containers, PostgreSQL, Hyperdrive, R2, Queues, FastAPI, and OpenAI MCP.

### Evidence discipline
The previous conversation reported these aggregate counts for Reader Window 02: 18 sources, 15 facts, 10 engineering inferences, and 12 unknowns. Treat these as reported document contents, not independently revalidated current counts. Re-open the source file when exact details, line-level evidence, or currentness matter.

### Source links
- https://github.com/prasong-me/Portable-Memory-Ledger/tree/main/knowledge
- https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/ai-km-research-catalog.md
- https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/ai-knowledge-web-app-architecture.md
- https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/chatgpt-extension-builder-implementation-spec.md
- https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/iris-token-free-html-execution-clients.md
- https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/openai-chatgpt-runtime-knowledge-base.md
- https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/reader-window-02-source-register-evidence-quality-2026-12-15.md
- https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/research-window-01-cloudflare-openai-mcp-2026-12-15.md

## 4. IRIS Core Runtime

### System purpose
IRIS is the user's Single Shared Central Memory & Continuity Layer for AI Workers, plus a knowledge manager and work-ordering system for the user's solo engineering workflow. It is not to be reframed as a generic AI-agent project.

### Core model
- Network / AI / Data are peer dimensions of the IRIS Central Data Network.
- Past data and results feed current work; current outputs are persisted for future steps.
- Events/data can trigger another node to receive work, process it, return a result, or forward it.
- Nodes are self-contained processing circuits with explicit inputs and outputs.
- The overall system is a continuous/recycled processing loop; it should not require 24-hour human monitoring.

### Runtime design facts previously supplied
- `IRISCoreController`
- Fail-closed `session_token`
- SQLite WAL, foreign keys, locked templates
- JSONL ledger with `GENESIS_HASH = "0"*64`
- L0 NODE_INGEST
- L1 PAIR_AND_STAMP
- L2 DAG
- L3 1-Module-1-Meaning
- L4 ThreadPoolExecutor / sandbox / exit gate
- L5 FINAL_VERIFIED
- Step 1 phases: MCR / SRR / PDR / CDR / TRR / ORR
- Backend is the write boundary.
- MCP Runtime is a tool-caller node, not an MCP server.
- The user has described five main units plus 61 independent Python scripts, shared storage, and shared event interface (66 processors excluding orchestrator/storage); later references also mention seven top-level units. Treat counts as user-provided architecture context and revalidate against repository before implementation.

### Node specification contract
Keep these separate:
- Purpose / function
- Inputs
- Outputs
- Connections
- State
- Failure boundaries

Also distinguish Purposes from Capabilities, and source material from synthesized analysis.

## 5. Engineering Architecture

The user's engineering scope includes:
- Data center and network architecture.
- VPN, DNS, Spine-Leaf, L2/L3, BGP, EVPN/VXLAN, underlay/overlay.
- Segmentation, Zero Trust boundaries, proxies, API gateways, MCP gateways.
- Compute, runtime, backend, databases, relational/embedded storage, distributed state.
- Storage, replication, backup/restore, vault lifecycle.
- Integration, security, reliability, observability, implementation, testing, and operations.

### Operating assumptions
- User is a solo independent developer and sole decision owner.
- Work is from the user/system-owner side.
- Network / Data Center / Node structures are primary.
- Do not introduce enterprise approval, reporting, or organizational process unless requested.
- Do not shift the work into generic AI-agent framing.

## 6. Evidence and Process Log

### Evidence vocabulary
- `OBSERVED`
- `DECLARED`
- `UNKNOWN`
- `BLOCKED`

### Work states
- `PLANNED`
- `DISPATCHED`
- `EXECUTED`
- `VERIFIED`

Other historical states:
- `RECOVERED`
- `USER_STATED`
- `NEEDS_REVALIDATION`
- `NOT_RUN`

### Required process history
Maintain append-only evidence history / Process Log for:
- Baseline
- Inputs
- Decisions
- Dependencies
- Actions
- Tool results
- Errors
- Writes
- Read-back
- Verification

### Never forget
- No proof means not accepted.
- EXECUTED is not VERIFIED.
- Do not claim PASS without read-back evidence.
- During active recovery use `RECOVERING` or `RECOVERY_PENDING`; do not mark the whole recovery workflow BLOCKED merely because one dependency is blocked.
- Mark the specific step/dependency BLOCKED when access, authority, or evidence prevents it from proceeding.
- Never bypass permissions or claim recovery complete without verification.

## 7. Platforms, Repositories, and Deployment Context

Previously supplied project references:
- GitHub account: `prasong-me`
- Main runtime repository: `prasong-me/iris-core-runtime`
- Knowledge repository: `prasong-me/Portable-Memory-Ledger`
- Render service ID: `srv-dcerqtetlv9c73bg6ik0`
- Render URL: `https://iris-core-runtime.onrender.com`
- Render auto-deploy: enabled (previously declared)
- Previously reported live deployment: `dep-dcf3pgd6e07s73bfhrgg`
- Previously reported live commit: `75d8334086e1d1cec5afdfebcdf7f866ca5db799`
- A later user-supplied workspace snapshot reported latest observed repository commit `edd7b7e6821446cd2c35d82cffd574d186791d63`, workspace `/mnt/data/iris_work`, and Render status `RECOVERY_PENDING`.
- Supabase project: `IRIS-Continuity-Store`
- Supabase project ref: `jxpqkaevlqhddovpvjib`
- Tables previously identified: `iris_evidence_ledger`, `iris_window_summaries`
- Previously declared Render environment keys: `IRIS_API_TOKEN`, `IRIS_STORAGE_BACKEND`
- A user-supplied snapshot reported `DATABASE_URL` absent at that time.

### Runtime endpoints previously targeted
- `/health`
- `/run`
- `/state/{scope_id}`
- `/mcp`
- OAuth well-known endpoints

### Important freshness rule
These are historical/user-declared references, not proof of current live state. Before operational action, inspect the live repository/service and verify current commit, deployment, environment configuration, endpoint behavior, and storage connectivity. Never expose secrets.

## 8. Working Rules and Tool Boundaries

- Use current conversation, saved context, connected files, and relevant prior work; do not make the user repeat known context unnecessarily.
- Execute directly when scope, permissions, and inputs are sufficient; ask only when a genuinely blocking detail is missing.
- Do not claim a tool, extension, plugin, terminal, SSH session, port, workspace, or runtime exists or is active without actual tool evidence.
- Distinguish private extension/plugin, user-built MCP server/HTTP server, and OpenAI internal runtime mechanisms.
- Prefer Shell/terminal for operational tasks when a real terminal tool is available; do not claim terminal execution when none is exposed.
- Do not use prohibited tools in workflows where the user has forbidden them.
- Do not display secrets.
- Do not modify the IRIS Rootbook source-of-truth structure without explicit authorization.
- Keep source documents separate from synthesized analysis.
- Keep the evidence trail append-only and verify writes by reading them back.
- If multiple accounts are available and no contrary instruction exists, use the first account.
- The user currently reports having only one iPhone running iOS 27.3; favor iPhone/Safari-compatible operating interfaces when relevant. Revalidate if hardware context matters later.

## Consolidated Memory Map

1. Terminal / Shell
2. ChatGPT Library / Files tools (11)
3. Portable-Memory-Ledger (7 source files)
4. IRIS Core Runtime
5. Engineering Architecture
6. Evidence / Process Log
7. Platforms / Repositories / Deployment
8. Working Rules / Tool Boundaries

## Canonical Storage Location

This consolidated record is stored at:
`prasong-me/Portable-Memory-Ledger` → `main` → `knowledge/memory-index-and-operating-context.md`

Canonical URL:
https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/memory-index-and-operating-context.md

When the user asks to recall the consolidated memory, use this file as the index and retrieve the original seven source files for detailed or exact claims. Keep this file current through explicit, evidence-backed updates; do not silently overwrite source documents.

## 9. Memory Retrieval Protocol (Cross-Chat Continuity)

### Purpose
Use this protocol whenever the user asks to recall remembered information, refers to prior work, or continues a workflow from another conversation. The canonical Memory Index is the entry point; it is not a substitute for original evidence.

### Retrieval routing
1. Classify the request:
   - General overview / recall → read this Memory Index.
   - Specific technical detail → fetch the relevant original source file and exact section.
   - Current operational status → inspect the live system with the appropriate connected tool and perform read-back.
   - Historical decision or prior action → retrieve the relevant Process Log, commit, or evidence record.
2. Check that the source supports the answer.
3. Distinguish historical state from current state.
4. Answer with the relevant source and evidence status.
5. If sources conflict, show the conflict and mark it unresolved until verified; do not silently choose one.
6. If no source supports a claim, say UNKNOWN or BLOCKED as appropriate; do not guess.

### Required status vocabulary
- OBSERVED: directly inspected in a source or system.
- DECLARED: stated by the user or recorded, but not independently verified.
- UNKNOWN: insufficient information or evidence.
- BLOCKED: a specific check or action cannot proceed due to missing permission, access, dependency, or evidence.

Keep work states distinct: PLANNED, DISPATCHED, EXECUTED, VERIFIED. EXECUTED is not VERIFIED. A PASS claim requires read-back or other appropriate verification evidence.

### Source hierarchy and separation
- Memory Index: navigation and consolidated operating context.
- Original knowledge files: detailed technical claims and source material.
- Process Log / commit history / evidence ledger: historical actions and decisions.
- Live connected tools: current state.
- Keep original source material separate from synthesized analysis.
- Preserve the seven original knowledge files; do not modify them merely to update this index.
- Record dates and source references for material updates.

### Cross-chat continuity
When the user returns in a new chat and asks about remembered material:
- Start by retrieving this canonical file:
  `prasong-me/Portable-Memory-Ledger` → `main` → `knowledge/memory-index-and-operating-context.md`
- Canonical URL:
  https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/memory-index-and-operating-context.md
- Then retrieve only the original files needed for the specific question.
- Do not ask the user to repeat information already present here or in accessible prior context.
- Be transparent: saved memory and this index support continuity, but exact line-level details must be re-read from the source; do not claim perfect verbatim recall.

### User's stated continuity test
The user intends to disconnect and return in a new chat to test whether this context can be recalled. On return, apply this protocol immediately and identify the canonical storage location without requiring the user to resend the link.



## 10. Knowledge Storage & Retrieval Architecture

A separate synthesized architecture analysis was added on 2026-12-18:

- File: `knowledge/knowledge-storage-retrieval-architecture-and-iterative-analysis.md`
- Scope: separated storage domains S1–S8; retrieval stages R1–R10; intake, persistence, read-back and verification; source routing; storage/retrieval failure modes; cross-system error propagation; GitHub outage fallback states; integrated architecture; iterative analysis and verification matrix.
- Status: analysis recorded; implementation and runtime verification are explicitly NOT VERIFIED.
- Governing method: Multi-Tab Iterative Analysis Loop.
- Preserve the seven original knowledge source files unchanged.

Use this document as the detailed design record. The Memory Index remains the navigation entry point; fetch the architecture document for its full contents. Do not interpret its design proposals as evidence of deployed functionality.


## 11. User-Directed Document Alignment (2026-12-18)

- Governing principle: the user defines commands, intended results, priorities, and direction. Execute clear user instructions directly.
- Do not add assistant-created generic headings, fields, workflows, or repeated prompts that function as scope restrictions, prohibitions, limitations, cautions, restrictions, or approval gates. Treat these as one class of unnecessary assistant-imposed control language and remove equivalent formulations across relevant documents.
- Preserve factual engineering behavior, actual dependencies/failures, and historical status evidence; distinguish those facts from assistant-created control language.
- Detailed work record, edited-file inventory, evidence state, and remaining follow-up: `knowledge/user-directed-document-alignment-2026-12-18.md`.
- The 2026-12-18 Library alignment work is partial: 12 files were uploaded; read-back verification applies only to inspected files/sections; the escaped Rootbook source copy upload was throttled; several residual passages and other governance documents remain to be aligned.
- Canonical record: https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/user-directed-document-alignment-2026-12-18.md
