# Reader Window 02 — Source Register and Evidence Quality Report
Date: 2026-12-15
Window: 02 — KNOWLEDGE READER
Status: COMPLETE — source normalization and evidence review performed
Parent route: execution-routes/iris-project-execution-route-50-windows-v1.md
Primary input: knowledge/research-window-01-cloudflare-openai-mcp-2026-12-15.md
Input blob SHA: 4de077a32b128ae7111e19a36d9cdda78e1fb48f
Prior handoff retained: handoffs/handoff-window-01-to-window-02-2026-12-15.md

This is a new additive reader artifact. No earlier research, architecture, specification, route, or handoff file was modified.

## 1. Reader scope and method

- Read the complete Window 01 research record and its Window 01 → 02 handoff.
- Read the 50-window controlling route, the current architecture reference, and the implementation specification as context only.
- Extracted and deduplicated every canonical URL in Window 01: 18 unique sources.
- Opened the 18 primary source URLs on 2026-12-15 and checked page titles, publisher identity, visible update dates, and directly stated claims where available.
- Distinguished directly documented facts (F), engineering inferences/recommendations (I), and unresolved/account-specific or not-yet-tested items (U).
- No account login, Cloudflare dashboard inspection, workspace inspection, code execution, infrastructure provisioning, or deployment was performed.

Evidence labels:
- VERIFIED-DOC: directly stated by an opened primary source on the access date; does not imply the user's account has the feature enabled.
- INFERENCE: engineering interpretation or proposed design derived from documented capabilities.
- NOT-OBSERVED: requires account evidence, a proof-of-concept, a benchmark, or an additional source.
- MUTABLE: re-check immediately before implementation or release.

## 2. Normalized source register

All 18 records below were opened from their canonical URLs on 2026-12-15. If a page did not expose a publication/update date in the retrieved view, its date is marked NOT OBSERVED rather than inferred.

### Cloudflare — React, Workers, Containers

| ID | Normalized title / publisher | Canonical URL | Visible update date | Verified claim / limitation | Relevance / evidence |
|---|---|---|---|---|---|
| CF-01 | React + Vite / Cloudflare Workers Docs | https://developers.cloudflare.com/workers/framework-guides/web-apps/react/ | 2026-09-05 | Official guide deploys React + Vite to Workers and describes SPA plus Worker API/full-stack setup. Does not establish this project's deployment has occurred. | Frontend target; VERIFIED-DOC; MUTABLE |
| CF-02 | Static Assets / Cloudflare Workers Docs | https://developers.cloudflare.com/workers/static-assets/ | 2026-11-30 | Static HTML/CSS/images and other files can be uploaded with a Worker; Worker versions have asset manifests and version-skew considerations. | Static frontend delivery; VERIFIED-DOC; MUTABLE |
| CF-03 | Containers overview / Cloudflare | https://developers.cloudflare.com/containers/ | 2026-12-03 | Containers are documented as available on Workers Paid; can run code built for different runtimes and are controlled by Worker code. | Python runtime candidate; VERIFIED-DOC for platform capability, NOT OBSERVED for account entitlement |
| CF-04 | Containers Get started / Cloudflare | https://developers.cloudflare.com/containers/get-started/ | 2026-12-09 | Guide uses a Worker and Durable Object Container API; deployment workflow requires a Docker-compatible engine for its local-image path. Example app is Go, not FastAPI. | Deployment mechanics; VERIFIED-DOC; FastAPI compatibility remains an inference |
| CF-05 | Deploy Containers / Cloudflare | https://developers.cloudflare.com/containers/guides/deploy/ | 2026-12-03 | Documents deployment with cf/Wrangler and warns deploys are not transactional; Worker activation and image/container rollout can be temporarily out of sync. | Release/rollback design; VERIFIED-DOC; MUTABLE |
| CF-06 | Limits and Instance Types / Cloudflare Containers | https://developers.cloudflare.com/containers/platform/limits/ | 2026-12-03 | Lists default instance types and CPU/memory/disk sizes; page says defaults and account limits can be increased. Actual account limits may differ. | Capacity planning; VERIFIED-DOC; MUTABLE; account limits NOT OBSERVED |

### Cloudflare — database, object storage, queues

| ID | Normalized title / publisher | Canonical URL | Visible update date | Verified claim / limitation | Relevance / evidence |
|---|---|---|---|---|---|
| CF-07 | Hyperdrive overview / Cloudflare | https://developers.cloudflare.com/hyperdrive/ | 2026-12-08 | Hyperdrive accelerates access to existing Postgres/MySQL databases from Cloudflare Workers; docs show Worker code reading the Hyperdrive binding. | Worker-to-database optimization; VERIFIED-DOC; MUTABLE |
| CF-08 | Connect to PostgreSQL / Cloudflare Hyperdrive | https://developers.cloudflare.com/hyperdrive/examples/connect-to-postgres/ | 2026-12-08 | Shows creating Hyperdrive for an existing PostgreSQL database and configuring a Worker binding/connection string. | PostgreSQL integration; VERIFIED-DOC; does not document direct Container binding access |
| CF-09 | Connection pooling / Cloudflare Hyperdrive | https://developers.cloudflare.com/hyperdrive/concepts/connection-pooling/ | 2026-12-08 | Hyperdrive maintains and adjusts a pool of connections to the origin database; configured connection limits and plan limits apply. | Pooling and capacity design; VERIFIED-DOC; MUTABLE |
| CF-10 | How R2 works / Cloudflare R2 | https://developers.cloudflare.com/r2/how-r2-works/ | 2026-12-08 | R2 is S3-compatible object storage; docs state no egress fees and strong consistency, and describe Workers binding, S3 API, and REST interfaces. | Object archive/artifacts; VERIFIED-DOC; pricing/limits MUTABLE |
| CF-11 | R2 Workers API / Cloudflare | https://developers.cloudflare.com/r2/get-started/workers-api/ | 2026-12-08 | A Worker can bind an R2 bucket and read/write objects through the Workers API. This is a Worker binding path, not proof of a Container-native binding. | Edge storage adapter; VERIFIED-DOC |
| CF-12 | Queues Getting started / Cloudflare | https://developers.cloudflare.com/queues/get-started/ | 2026-12-06 | Guide creates a queue, producer Worker, and consumer Worker; docs also identify an HTTP publishing path for services outside Workers. | Async processing; VERIFIED-DOC; MUTABLE |
| CF-13 | How Queues works / Cloudflare | https://developers.cloudflare.com/queues/reference/how-queues-works/ | 2026-04-21 | Queue messages support asynchronous producer/consumer processing; message order is not guaranteed. Consumers must not assume FIFO. | Idempotency/state machine requirements; VERIFIED-DOC |

### OpenAI — Apps SDK, MCP, extensions

| ID | Normalized title / publisher | Canonical URL | Visible update date | Verified claim / limitation | Relevance / evidence |
|---|---|---|---|---|---|
| OA-01 | Building with the Apps SDK / OpenAI Help Center | https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk | Updated 3 days before access (page display) | Apps SDK is described as preview, built on MCP, and supports app logic plus UI inside ChatGPT; docs describe building, testing with custom MCP app setup, and submission preparation. | ChatGPT app lifecycle; VERIFIED-DOC; preview status and availability MUTABLE |
| OA-02 | Connecting custom MCP servers in ChatGPT / OpenAI Help Center | https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt | Updated 3 days before access (page display) | Page states custom MCP server connections and full MCP support are available on ChatGPT Business and Enterprise/Edu on ChatGPT web; admins/owners and authorized developers have controlled connect/test/publish workflows. | Critical eligibility gate; VERIFIED-DOC; MUTABLE; user's plan/workspace NOT OBSERVED |
| OA-03 | MCP server and UI quickstart / OpenAI Developers | https://developers.openai.com/plugins/build/app-quickstart | NOT OBSERVED in page view | Quickstart builds an MCP server exposing tools and an optional UI; the UI is optional and uses the MCP Apps host pattern. | Generator templates and compatibility; VERIFIED-DOC |
| OA-04 | Plugin Extensions / OpenAI Developers | https://developers.openai.com/plugins/build/extensions | NOT OBSERVED in page view | MCP Extensions add ChatGPT-specific surfaces including sidebar, composer, and file viewers; docs link TypeScript/Python SDKs and a protocol specification. | Optional extension adapter; VERIFIED-DOC; supported surface/version details MUTABLE |
| OA-05 | MCP Extensions repository / OpenAI | https://github.com/openai/mcp-extensions | NOT OBSERVED in page view | Official OpenAI repository for MCP Extensions implementation/specification material, linked by the developer docs. | Upstream SDK/spec source; VERIFIED-DOC; pin commit/release before use |

## 3. Verified facts — direct source statements

- F-01: Cloudflare's React guide documents React + Vite deployment on Workers and a Worker API/full-stack application pattern. Sources: CF-01, CF-02.
- F-02: Workers Static Assets are version-associated; deployment version skew is a documented concern. Source: CF-02.
- F-03: Cloudflare Containers are a Workers Paid capability and are controlled through Worker code. Source: CF-03.
- F-04: Container instance types expose CPU, memory, and disk sizing; published limits are defaults that may be increased. Source: CF-06.
- F-05: Cloudflare's Container examples use Worker/Container routing; the getting-started example uses Go. Sources: CF-03, CF-04.
- F-06: Container deployment may not be transactional and rollout can leave Worker and Container versions temporarily mismatched. Source: CF-05.
- F-07: Hyperdrive is documented for database access from Workers and supports existing PostgreSQL databases. Sources: CF-07, CF-08.
- F-08: Hyperdrive manages an origin connection pool. Source: CF-09.
- F-09: R2 is S3-compatible object storage; Workers can access R2 through a bucket binding. Sources: CF-10, CF-11.
- F-10: Queues uses producer/consumer patterns for asynchronous processing; ordering is not guaranteed. Sources: CF-12, CF-13.
- F-11: OpenAI describes Apps SDK as preview, based on MCP, with logic and optional UI for ChatGPT apps. Source: OA-01.
- F-12: OpenAI documents a custom MCP server connection workflow with private testing and separate workspace publication controls. Source: OA-02.
- F-13: The current Help Center page states custom MCP server connections/full MCP support are available to ChatGPT Business and Enterprise/Edu customers on ChatGPT web. Source: OA-02.
- F-14: OpenAI's quickstart distinguishes an MCP server/tool capability from optional UI. Source: OA-03.
- F-15: MCP Extensions are an optional layer for ChatGPT surfaces such as sidebar, composer, and file viewers. Sources: OA-04, OA-05.

## 4. Engineering inferences and recommendations — not vendor guarantees

- I-01: React + Vite on Workers Static Assets is the strongest documented default for this project's new frontend, subject to the project's own build and routing tests. Derived from F-01/F-02.
- I-02: FastAPI can be evaluated as a Container workload because Containers run applications built for different runtimes; however, the official getting-started example is Go. A FastAPI proof-of-concept is required before calling it validated. Derived from F-03/F-05.
- I-03: Keep the Cloudflare Worker as edge/static gateway and route to a separately containerized FastAPI service. This follows the documented Worker-controlled Container pattern; exact production topology remains a design decision.
- I-04: Treat managed PostgreSQL as canonical relational storage and use a normal TLS database connection pool from FastAPI initially. Do not design the Container as though it receives a Workers Hyperdrive binding.
- I-05: A Worker-mediated database adapter could use Hyperdrive, but this adds a network/API boundary and must be benchmarked and threat-modeled before adoption.
- I-06: R2 is a suitable candidate for immutable source captures, normalized archive files, assets, and generated packages; private access policy and retention controls must be implemented by the application.
- I-07: Queue consumers need idempotency keys, durable job state, retry policy, dead-letter handling, and duplicate-delivery tests because ordering is not guaranteed.
- I-08: Container local disk must not be treated as the canonical durable archive; use object storage/database-backed state.
- I-09: Keep base MCP tools separate from optional MCP Apps UI and ChatGPT-specific Extensions so portable MCP behavior is not coupled to ChatGPT-only surfaces.
- I-10: Treat source code generation, successful build, deployment, ChatGPT connection, workspace installation/publication, and public directory submission as separate lifecycle states.

## 5. Unresolved / NOT OBSERVED register

| ID | Unknown or validation item | Why unresolved | Required evidence / owner window |
|---|---|---|---|
| U-01 | User's Cloudflare account plan and Containers entitlement | Documentation says Workers Paid; no account-level evidence was inspected. | Account dashboard/authorized account read; Window 41 |
| U-02 | Actual Container instance limits, custom sizing entitlement, concurrency and regional behavior for the target account | Public defaults do not establish account-specific limits or workload capacity. | Account limits + workload PoC/benchmark; Windows 04, 41 |
| U-03 | FastAPI Container startup, health/readiness, cold start, request timeout and scale behavior | No FastAPI image was built or run. | Minimal isolated FastAPI Container PoC; Windows 04, 17, 44 |
| U-04 | FastAPI Container outbound TLS reachability to the selected PostgreSQL provider | No provider selected and no network test performed. | Provider selection + TLS connectivity integration test; Windows 12, 18, 43–44 |
| U-05 | Whether a Worker-mediated Hyperdrive bridge is needed or beneficial | No measured latency/throughput comparison. | Architecture decision and benchmark; Windows 12, 38 |
| U-06 | Managed PostgreSQL provider, region, pgvector support/version, backup/restore and credentials | No provider/region selected or account inspected. | Provider decision, service evidence and restore test; Windows 14, 43 |
| U-07 | R2 buckets, access keys/bindings, location and private-access enforcement | No bucket was created or tested. | Authorized R2 configuration + access-denial test; Windows 23, 42, 46 |
| U-08 | Queue account configuration, quotas, retry/DLQ settings and external FastAPI producer path | Docs provide patterns, not this project's configured resources. | Queue configuration + integration tests; Windows 22, 24, 46 |
| U-09 | ChatGPT plan/workspace eligibility, admin role, custom-app setting and authorized developer access | OpenAI docs specify eligible tiers and admin controls; user's workspace was not inspected. | Authorized workspace evidence; Windows 48–49 |
| U-10 | Exact MCP protocol revision, SDK package versions, extension API compatibility and current supported surfaces | Docs/repositories are rolling; no release pin or conformance run performed. | Pin spec/SDK commit and run compatibility tests; Windows 03, 32–36 |
| U-11 | Domain ownership, DNS, TLS, production secrets, service identities, backups and observability | No account/resource configuration was inspected. | Deployment readiness evidence; Windows 15, 41–47 |
| U-12 | Rights to retain/capture each external source and user-uploaded material | No rights/consent policy or source-by-source license review was performed. | Data-rights policy and review workflow; Window 05 and Window 08 |

## 6. Conflicts, duplication, stale claims and corrections

1. **Hyperdrive scope:** Window 01 correctly warns against assuming a Container can directly consume a Workers binding. The opened official pages describe Hyperdrive in Worker code. Preserve this boundary. Do not interpret it as proof that no network-mediated architecture is possible; such a bridge would be a separate unvalidated design.
2. **FastAPI support:** Window 01's phrase “viable candidate” is an engineering inference, not a Cloudflare vendor certification of FastAPI. Containers run applications built for different runtimes, but the opened quickstart example is Go. Mark FastAPI compatibility as pending a proof-of-concept.
3. **Containers eligibility:** Window 01 says Containers are paid-plan capability. The current overview explicitly says Workers Paid. This is a documented product requirement, but this account's plan remains NOT OBSERVED.
4. **ChatGPT eligibility:** Window 01's general mention of workspace policies was incomplete for a build decision. The current Help Center page explicitly states Business and Enterprise/Edu availability for custom MCP server connections/full MCP support on ChatGPT web. Treat this as a hard eligibility gate, subject to re-check because plan availability can change.
5. **Apps SDK maturity:** Apps SDK is explicitly described as preview by the Help Center. Do not represent it as a generally available stable API.
6. **Queues ordering:** Any design or future implementation that assumes FIFO is incorrect; the official reference says delivery order is not guaranteed.
7. **Static asset rollout:** Workers static assets are tied to Worker versions; plan for version skew during deployment.
8. **Duplication:** CF-03/04/05/06 are separate overview, getting-started, deployment and limits references—not duplicate evidence. CF-07/08/09 cover overview, PostgreSQL connection and pooling separately. OpenAI OA-01/OA-02/OA-03/OA-04/OA-05 are complementary lifecycle, connection, quickstart, extension and source-code references.
9. **Date handling:** Rolling documentation may change after this access date. Any date not visible on the source page remains NOT OBSERVED. No date was backfilled from search snippets.

## 7. Evidence quality assessment

- Source records normalized: 18 unique URLs (13 Cloudflare, 5 OpenAI).
- Direct facts: 15 claim records (F-01 through F-15).
- Engineering inferences: 10 records (I-01 through I-10).
- Unresolved items: 12 records (U-01 through U-12).
- All extracted platform claims are linked to one or more primary vendor sources.
- Account entitlement, resource creation, integration, runtime behavior and deployment have not been observed.
- No claim in this report means the application, API, database, R2 bucket, Queue, MCP endpoint, or ChatGPT connection exists.

Overall evidence quality: GOOD for public platform documentation; INCOMPLETE for account-specific readiness and runtime validation.

## 8. Window 03 input and gaps

Window 03 is **RESEARCH — OpenAI Apps SDK / MCP / Extensions deep dive** per the controlling 50-window route. It must not be replaced by a generic architecture task.

Required focus:
1. Pin the current MCP specification revision and transport requirements relevant to ChatGPT.
2. Validate tool discovery/call schemas, annotations, error semantics and authorization behavior.
3. Validate Apps SDK UI resource registration, host bridge and security/CSP requirements.
4. Validate MCP Extensions TypeScript/Python SDK versions, extension declarations, supported surfaces and compatibility.
5. Validate ChatGPT custom MCP connection requirements, account/workspace eligibility, developer/admin permissions, and distinction among connect, test, publish and directory submission.
6. Produce a versioned compatibility matrix with source URLs, visible dates, confirmed facts, assumptions and NOT OBSERVED account-specific gates.
7. Do not generate code, deploy, or change prior documents.

Critical handoff warnings:
- Apps SDK is currently described as preview.
- Custom MCP server connections/full MCP support are currently documented for Business and Enterprise/Edu on ChatGPT web.
- Basic MCP tools, MCP Apps UI, and MCP Extensions are distinct targets.
- The user's actual plan/workspace eligibility remains NOT OBSERVED.

## 9. Retained inputs and lineage

- Window 01 research (unchanged): https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/research-window-01-cloudflare-openai-mcp-2026-12-15.md
- Window 01 → 02 handoff (unchanged): https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/handoffs/handoff-window-01-to-window-02-2026-12-15.md
- Controlling route (unchanged): https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/execution-routes/iris-project-execution-route-50-windows-v1.md
- Architecture reference (read-only context): https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/ai-knowledge-web-app-architecture.md
- Implementation specification (read-only context): https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/knowledge/chatgpt-extension-builder-implementation-spec.md

## 10. Change log

- 2026-12-15: Added Window 02 source register and evidence-quality report. 18 sources normalized; 15 direct fact claims, 10 engineering inferences, 12 unresolved items. No prior artifact modified. No implementation or deployment performed.
