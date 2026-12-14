# Handoff Package — Window 01 to Window 02
Date: 2026-12-15
Package version: 1
Status: READY FOR WINDOW 02
Prior work is retained; this package is additive.

## Receiving window
WINDOW 02 — KNOWLEDGE READER

## Required task
Read and validate the research record produced by Window 01. This is a reading, extraction, normalization, and evidence-quality task. Do not implement code, deploy infrastructure, or modify prior architecture documents.

## Primary input
- Research record: https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/research-window-01-cloudflare-openai-mcp-2026-12-15.md
- Repository: prasong-me/Portable-Memory-Ledger
- File: knowledge/research-window-01-cloudflare-openai-mcp-2026-12-15.md
- Research commit: 6d8355d5d66b4f80ce2a5055393823af64a8c058
- Verified file SHA: 4de077a32b128ae7111e19a36d9cdda78e1fb48f

## Context that must be preserved
The project is a real full-stack AI Knowledge Archive and ChatGPT MCP Extension Generator. The platform direction is Cloudflare-first:
- React + Vite on Cloudflare Workers Static Assets
- FastAPI on Cloudflare Containers
- Managed PostgreSQL as canonical relational database
- Cloudflare R2 for private object/archive/artifact storage
- Cloudflare Queues for asynchronous jobs
- OpenAI-compatible MCP endpoint over HTTPS

Important technical boundary: Hyperdrive is a Worker-to-PostgreSQL connection pooling/acceleration feature. Do not assume a FastAPI process in a Container can directly consume a Workers Hyperdrive binding. The current proposed FastAPI path is managed PostgreSQL over TLS with a normal application connection pool, pending a proof-of-concept.

## Window 02 deliverables
1. Produce a normalized source register with one record per source:
   - source ID
   - title
   - publisher / author
   - canonical URL
   - publication/update date if visible
   - access date
   - source category
   - key claims supported
   - limitations / caveats
   - implementation relevance
   - confidence / evidence status
2. Separate facts directly stated by official documentation from engineering recommendations/inferences.
3. Identify duplicated sources and conflicting or stale statements.
4. Flag all mutable facts that require re-check before implementation/deployment (Cloudflare plan eligibility, container sizes/limits, Workers/Pages guidance, OpenAI ChatGPT MCP availability and workspace policy).
5. Do not invent missing publication dates, features, limits, or account entitlements. Mark unknown as NOT OBSERVED.
6. Preserve all source URLs and the full original Window 01 record.
7. Create a new additive reader output file; do not overwrite the research record or prior knowledge documents.

## Acceptance criteria
- Every extracted claim links to at least one primary source.
- Facts, interpretations, and recommendations are clearly distinguished.
- No unsupported claim is promoted to a verified fact.
- Known platform boundaries and unresolved verification items are explicit.
- Output is committed to GitHub and read back to verify content and commit.

## Required return format
Return:
- output file path and GitHub URL
- commit SHA and verified file SHA
- number of sources normalized
- number of claims marked verified / inferred / unresolved
- concise list of gaps for Window 03 — SYSTEM ARCHITECTURE

## Next handoff
After Window 02 is complete, prepare a separate handoff package for Window 03 — SYSTEM ARCHITECTURE. Window 03 must use the normalized evidence and must not begin implementation.
