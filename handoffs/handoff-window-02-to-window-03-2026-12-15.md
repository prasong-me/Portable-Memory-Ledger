# Handoff Package — Window 02 to Window 03
Date: 2026-12-15
Package version: 1
Status: READY FOR WINDOW 03
Prior windows and artifacts remain retained. This handoff is additive.

## Receiving window

WINDOW 03 — RESEARCH: OpenAI Apps SDK / MCP / Extensions deep dive

## Window 02 completion evidence

- Reader output: https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/reader-window-02-source-register-evidence-quality-2026-12-15.md
- Output file: knowledge/reader-window-02-source-register-evidence-quality-2026-12-15.md
- Output commit: eda74df1fad43fe980892ced3cc9809cca5fa52f
- Read-back verified file/blob SHA: 573794b8db13ce13c6f4748039c83de15815d1ef
- Read-back size: 21,112 characters
- Verification: all eight content checks passed.
- Sources normalized: 18 unique primary-source URLs (13 Cloudflare, 5 OpenAI).
- Claims: 15 direct documented facts, 10 engineering inferences, 12 unresolved items.
- No code was generated, no infrastructure was provisioned, and no deployment or ChatGPT connection was attempted.

## Required retained inputs

1. Window 01 research:
   https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/research-window-01-cloudflare-openai-mcp-2026-12-15.md
2. Window 01 → 02 handoff:
   https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/handoffs/handoff-window-01-to-window-02-2026-12-15.md
3. Window 02 normalized source register:
   https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/reader-window-02-source-register-evidence-quality-2026-12-15.md
4. Controlling 50-window route:
   https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/execution-routes/iris-project-execution-route-50-windows-v1.md
5. Parallel analysis addendum:
   https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/execution-routes/iris-50-window-parallel-analysis-v1.md
6. Architecture reference:
   https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/ai-knowledge-web-app-architecture.md
7. ChatGPT Extension Builder specification:
   https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/chatgpt-extension-builder-implementation-spec.md

## Required task

Perform a source-backed technical deep dive into OpenAI's Apps SDK, MCP server integration, MCP Apps UI, and MCP Extensions. This is a research/compatibility task only. Do not implement code, deploy services, or modify previous artifacts.

### Required investigations

1. Pin the current Model Context Protocol specification revision and relevant transport requirements.
2. Validate MCP initialization, capability discovery, tool input/output schemas, annotations, error handling, and authorization boundaries.
3. Validate Apps SDK architecture, UI resource registration, host bridge behavior, CSP/security requirements, and testing workflow.
4. Validate OpenAI MCP Extensions TypeScript and Python SDK package versions, extension declarations, supported ChatGPT surfaces, and compatibility constraints.
5. Validate ChatGPT custom MCP server connection requirements, supported account/workspace tiers, web/mobile surface constraints, admin/developer roles, and connection/test/publish lifecycle.
6. Distinguish at minimum:
   - data-only MCP server/plugin,
   - ChatGPT App using Apps SDK,
   - portable MCP Apps UI,
   - OpenAI MCP Extensions,
   - workspace custom-app connection,
   - public directory submission.
7. Create a compatibility matrix with source IDs/URLs, visible update dates, directly documented facts, assumptions, mutable fields, and NOT OBSERVED account-specific gates.
8. Identify version pinning strategy and a minimum conformance test list for future Window 32–36 implementation/QA.

## Mandatory facts and caveats to preserve

- Apps SDK is described by OpenAI Help Center as preview at the time of Window 02 review.
- OpenAI Help Center currently states custom MCP server connections and full MCP support are available to ChatGPT Business and Enterprise/Edu customers on ChatGPT web. Re-check before release.
- Basic MCP tools, optional MCP Apps UI, and ChatGPT-specific MCP Extensions are separate capability layers.
- Successful source generation or deployment must never be represented as ChatGPT connection, workspace installation, publication, or directory approval.
- User's actual ChatGPT plan/workspace eligibility and administrator permissions remain NOT OBSERVED.
- Do not invent SDK versions, protocol revision numbers, transport support, account entitlements, or feature availability. Cite exact official sources and mark unknowns NOT OBSERVED.

## Required output and acceptance criteria

Create a new additive file:
knowledge/research-window-03-openai-apps-sdk-mcp-extensions-compatibility-2026-12-15.md

The output must:
- include source register and compatibility matrix;
- separate documented facts from engineering inference;
- include visible publication/update dates or NOT OBSERVED;
- identify mutable product/account facts;
- provide explicit unknowns and a conformance test checklist;
- preserve all prior files unchanged;
- be committed and read back with commit SHA, file/blob SHA, and content checks.

After acceptance, create:
handoffs/handoff-window-03-to-window-04-2026-12-15.md

The controlling route identifies Window 04 as Cloudflare runtime/platform limits research. Do not skip or reorder windows.

## Copy-ready launch instruction

Start WINDOW 03 — RESEARCH: OpenAI Apps SDK / MCP / Extensions deep dive. Read the Window 02 reader output and this handoff package. Validate all claims against current official OpenAI and MCP primary sources, pin exact revisions/SDK versions only when directly observed, and produce the compatibility matrix and conformance checklist as a new additive GitHub file. Read back and verify the commit and file SHA, then create the Window 03 → Window 04 handoff. Do not modify prior files, write application code, or deploy infrastructure.

## Window 02 status

COMPLETE — source normalization, evidence classification, gap register, read-back verification, and Window 03 handoff completed. Window 03 is next. Windows 04–50 remain NOT STARTED.
