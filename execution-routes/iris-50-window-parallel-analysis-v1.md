# IRIS 50-Window Parallel Analysis — Control Addendum v1
Date: 2026-12-15
Parent route: execution-routes/iris-project-execution-route-50-windows-v1.md
Parent route commit: 926702b27754ecb73f0a1e2645b7fbb56b64bf6c
Status: ANALYSIS BASELINE — all 50 windows reviewed as one plan
This is additive. It does not replace the 50-window route, close any conversation, or mark unexecuted windows complete.

## 1. Control interpretation
The 50-window route is the controlling project plan. This addendum analyzes all 50 work packages together for dependencies, parallelizable work, critical path, shared acceptance gates, and cross-window risks.

Parallel analysis means all 50 work packages are reviewed together now. Controlled execution means deliverables are completed and accepted under their assigned window numbers. Downstream implementation/deployment gates cannot pass before required upstream evidence exists.
A ChatGPT conversation/window is a separate UI conversation. The assistant cannot open, close, or manage 50 UI conversations automatically. The user retains old conversations; this repository retains durable project history and handoff packages.

## 2. Phase-level analysis

### Phase A — Windows 01–05: Research and source validation
Purpose: remove platform, protocol, legal, and security uncertainty before requirements and architecture are frozen. W02–W05 can research separate domains in parallel after W01. W06 consolidates. Main risk: mutable vendor claims become design assumptions without revalidation. Gate: primary-source register, fact/inference split, unresolved questions, freshness flags.

### Phase B — Windows 06–10: Knowledge processing and product requirements
Purpose: convert research and existing specifications into a traceable product contract. W07–W09 can be analyzed concurrently; W10 consolidates and freezes MVP scope. Main risk: duplicated or conflicting requirements and missing rights/operations constraints. Gate: requirements trace to sources, workflows, and acceptance tests.

### Phase C — Windows 11–15: Architecture
Purpose: freeze system boundaries, deployment topology, service contracts, data model, and security controls. W11–W15 can be drafted in parallel against the same requirements baseline, then reconciled. Main risk: unverified Cloudflare entitlements or treating Worker-only bindings as directly available to FastAPI Containers. Gate: architecture decisions, data contracts, trust boundaries, threat model.

### Phase D — Windows 16–20: Source code foundation
Purpose: create reproducible, secure application foundation. Some tooling and service work can proceed on separate branches after architecture contracts are frozen. Main risk: schema, configuration, auth, and audit decisions diverge. Gate: clean build, migrations, tests, secret hygiene, health/readiness, audit trace.

### Phase E — Windows 21–25: Knowledge archive
Purpose: ingest, store, normalize, preserve, and export knowledge. Domain, storage, and parser work can proceed in parallel after shared interfaces are frozen. Main risk: unauthorized capture, non-offline archive, or overwritten versions. Gate: authenticated ingestion, private R2, provenance, rights status, immutable versions, offline integrity.

### Phase F — Windows 26–30: Retrieval and knowledge experience
Purpose: reliable search, grounded retrieval, and knowledge administration. Retrieval engine and UI can develop independently against API contracts; RAG depends on retrieval. Main risk: missing embedding lineage, citations, or restricted-content filtering. Gate: reproducible indexing, retrieval evaluation, grounded citations, end-to-end UI workflow.

### Phase G — Windows 31–35: MCP Extension Generator
Purpose: create, validate, package, and version MCP integrations. Project domain, capability schema, and templates can proceed in parallel after contracts are agreed; packaging depends on generator output. Main risk: excessive permissions, unsafe side effects, invalid schemas, or implying package creation equals installation. Gate: generated server builds, schemas validate, scopes explicit, package integrity/provenance recorded.

### Phase H — Windows 36–40: QA
Purpose: verify protocol, security, performance, accessibility, and complete workflow. Protocol/security/performance/UI QA can run concurrently on a frozen candidate; W40 integrates. Main risk: testing mocks only. Gate: conformance, no unresolved critical/high findings, benchmark, accessibility, E2E evidence.

### Phase I — Windows 41–46: Cloudflare deployment
Purpose: establish production infrastructure and deploy. Account readiness, infrastructure templates, and database readiness can be prepared concurrently; rollout follows gates. Main risk: plan mismatch, public private-bucket exposure, leaked secrets, absent rollback. Gate: entitlement evidence, validated config, DB backup/restore, deployed API/UI, R2/Queues validation, monitoring.

### Phase J — Windows 47–50: ChatGPT integration and final release
Purpose: expose MCP, connect ChatGPT, authorized rollout, and operations handover. Workspace-policy research can run alongside endpoint preparation; connection follows deployment. Main risk: conflating package creation, deployment, connection, installation, and publication. Gate: endpoint/tool-call evidence, connection state, approval/rollout evidence, final runbooks.

## 3. Window-by-window control matrix
| Window | Workstream | Required input | Exit evidence | Critical dependency |
|---|---|---|---|---|
| 01 | Cloudflare/OpenAI MCP research | User objective | Primary-source research + handoff | None — complete |
| 02 | Normalize research sources | W01 record | Source register; facts vs inferences | W01 |
| 03 | OpenAI Apps/MCP deep dive | W01–W02 | Compatibility matrix | Current OpenAI docs |
| 04 | Cloudflare limits research | W01–W02 | Runtime/plan/limits matrix | Current Cloudflare docs |
| 05 | Security/privacy/rights research | Existing policy docs | Controls/source register | Primary security/legal sources |
| 06 | Consolidated source library | W01–W05 | Deduplicated catalog | W02–W05 |
| 07 | Requirements extraction | Specs + source catalog | Traceable requirements | W06 |
| 08 | Data/content policy | Rights/security sources | Capture/retention policy | W05–W06 |
| 09 | User workflows | Product objective/specs | Workflow map | W06–W07 |
| 10 | MVP acceptance scope | W07–W09 | MVP + acceptance criteria | W07–W09 |
| 11 | System context | Requirements | Context diagram/ADRs | W10 |
| 12 | Cloudflare topology | W04, W10 | Deployment topology | W04, W11 |
| 13 | Backend boundaries | W07, W10 | Service/API contracts | W11 |
| 14 | Data/object model | W08, W13 | ERD/schema/object contract | W08, W13 |
| 15 | Security/operations architecture | W05, W11–W14 | Threat model/control design | W11–W14 |
| 16 | Repo/monorepo foundation | W11–W15 | Build/tooling baseline | Architecture freeze |
| 17 | FastAPI skeleton | W13, W16 | API boot/tests | W16 |
| 18 | PostgreSQL integration | W14, W16–W17 | Migration/DB tests | DB contract |
| 19 | Identity/access | W15, W17–W18 | AuthZ tests | Identity model |
| 20 | Audit/config | W15–W19 | Audit/config tests | Core app |
| 21 | Knowledge domain | W08, W14, W19 | Domain models/tests | DB/auth |
| 22 | Ingestion API | W21 | API/job tests | Knowledge domain |
| 23 | R2 adapter | W12, W14, W21 | Private storage tests | R2 config |
| 24 | Parsing/normalization | W08, W21–W23 | Parser fixture tests | Rights + ingestion |
| 25 | Offline exporter | W21, W23–W24 | Offline/hash tests | Normalized content |
| 26 | Chunk/embed pipeline | W21, W24 | Reproducible indexing tests | Normalized content |
| 27 | Search/retrieval | W14, W26 | Retrieval evaluation | Index schema |
| 28 | RAG service | W27, provider policy | Grounded-answer tests | Retrieval |
| 29 | React knowledge UI | W13, W21–W22 | UI/API tests | API contracts |
| 30 | Knowledge administration | W21–W29 | E2E knowledge flow | UI + domain |
| 31 | Extension project domain | W13–W15, W19 | Domain/API tests | Auth + architecture |
| 32 | Capability designer | W03, W15, W31 | Schema/scope tests | MCP contract |
| 33 | MCP templates | W03, W31–W32 | Generated server builds | Capability schema |
| 34 | MCP UI resources | W03, W32–W33 | UI compatibility tests | Apps SDK contract |
| 35 | Package builder | W31–W34 | ZIP/hash/SBOM tests | Generator output |
| 36 | MCP protocol QA | W33–W35 | Protocol conformance | Generated server |
| 37 | Security QA | W15, W19, W32–W35 | Findings + retests | Security candidate |
| 38 | Performance QA | W17–W30 | Load/capacity report | Stable backend |
| 39 | UI/accessibility QA | W29–W30 | Accessibility report | Stable UI |
| 40 | E2E regression | W25–W39 | Full regression evidence | Integrated candidate |
| 41 | Cloudflare readiness | Account/plan access | Entitlement evidence | Cloudflare account |
| 42 | Infra configuration | W12, W41 | Validated config | Account readiness |
| 43 | PostgreSQL provisioning | W14, W41 | TLS/backup/restore evidence | Provider access |
| 44 | FastAPI deployment | W17–W20, W42–W43 | Live health + DB smoke tests | Infra + DB |
| 45 | Frontend deployment | W29, W42, W44 | Live UI/API smoke tests | API route |
| 46 | R2/Queues production checks | W23–W24, W42, W44 | Production integration tests | Deployed services |
| 47 | Public MCP endpoint | W33–W36, W44 | HTTPS discovery/tool test | Deployed MCP service |
| 48 | ChatGPT connection | W47 + account access | Connection/tool-call evidence | Reachable endpoint |
| 49 | Workspace rollout | W48 + admin policy | Install/rollout/rollback evidence | Workspace approval |
| 50 | Final acceptance/handover | W01–W49 | Signed delivery pack | All gates |

## 4. Critical path and parallel tracks
Critical path: W01 → W02–W05 → W06 → W07–W10 → W11–W15 → W16–W20 → W21–W25 → W26–W30 and W31–W35 → W36–W40 → W41–W46 → W47–W49 → W50.
After shared foundation and contracts stabilize, knowledge retrieval/UI (W26–W30) and MCP generator (W31–W35) are two parallel product tracks. They converge in integrated QA (W40) and final acceptance (W50).

## 5. Global blockers — current evidence state
1. Cloudflare plan and Containers entitlement: NOT OBSERVED at account level.
2. Selected Container runtime limits and networking: NOT OBSERVED in a live account.
3. Managed PostgreSQL provider, region, credentials, backup policy: NOT SELECTED / NOT OBSERVED.
4. Domain ownership and DNS control: NOT OBSERVED.
5. R2 bucket and Queues resources: NOT CREATED / NOT OBSERVED.
6. ChatGPT account/workspace eligibility and admin permission for custom MCP apps: NOT OBSERVED.
7. Production secrets and service identities: NOT CONFIGURED / NOT OBSERVED.
8. Rights policy for arbitrary web captures/uploads: requires product policy before production.
9. Repository implementation state must be re-inspected before coding; previous conversation reports are not a live repository audit.

## 6. Cross-cutting controls
- Provenance: source URL, publisher, capture time, content hash, rights status, parser version, transformation history.
- Immutability: create a new document/version on recapture; never silently replace archived evidence.
- Security: least privilege, tenant isolation, secret manager, audit events, rate limits, SSRF controls, prompt-injection boundaries.
- Reliability: idempotent queue consumers, retries, dead-letter handling, health/readiness, backups, restore drills.
- Quality: unit/integration/contract/E2E tests, accessibility, performance, SBOM and dependency scanning.
- Release semantics: generated source != built package != deployed endpoint != connected ChatGPT app != workspace-installed/published app.

## 7. Route control state
- Window 01: COMPLETE and retained.
- Window 02: NEXT ACTIVE WORK WINDOW.
- Windows 03–50: NOT STARTED; analyzed in this plan only.
- Parallel analysis coverage: 50/50 work packages.
- Execution completion: 1/50 windows.
- No claim is made that 50 ChatGPT conversations were opened or 50 deliverables were executed.

## 8. Operating rule
Use the parent 50-window route and this addendum as the control baseline. Analyze dependencies across all windows together, but create and accept deliverables under their assigned window number. On completion of each active window, write a new additive output and handoff to the next numbered window. Never close, delete, or overwrite prior windows, records, or commits.

## 9. Next action
Start Window 02 — Knowledge Reader using the existing handoff:
https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/handoffs/handoff-window-01-to-window-02-2026-12-15.md

## 10. Additive execution-state update — 2026-12-15

This update is appended; Sections 1–9 above remain retained verbatim.

- Window 01: COMPLETE.
- Window 02: COMPLETE — reader report and Window 02→03 handoff created, read back, and verified.
- Windows 03–50: NOT STARTED.
- Parallel analysis coverage: 50/50 work packages.
- Execution completion: 2/50 windows.
- Current execution cursor: Window 03 — OpenAI Apps SDK / MCP / Extensions research.

Evidence:
- Reader report blob SHA: `573794b8db13ce13c6f4748039c83de15815d1ef`.
- Window 02→03 handoff blob SHA: `108302680a5df4e229869fa11cba3df719685309`.
- Controlling route appended with this same Window 02 completion record; route blob SHA after update: `d4d673a60c0b8abdc678ecf32b04a45d5e8ea8c2`.

Correction: the prior Section 7 state (Window 02 NEXT ACTIVE; execution 1/50) is preserved as a historical snapshot. This appended record is the current state and supersedes it operationally without deleting or rewriting the earlier snapshot.


## 11. Additive acceptance-policy correction — actual work and visible result required (2026-12-15)

This section is appended. Sections 1–10 and all historical state snapshots remain retained verbatim.

A 50-window work package is not accepted by document creation alone. Every window requires actual scope-specific work, an inspectable user-facing result in the correct work window or linked live runtime, exercised workflow, and verification evidence. Reports and handoffs are supporting audit records only.

Current reclassification under this acceptance rule:
- Window 01: research artifacts retained; not accepted as a complete working window.
- Window 02: source-review artifacts retained; not accepted as a complete working window.
- Windows 03–50: not started under the new acceptance rule.
- Historical 1/50 and 2/50 execution claims above remain as historical snapshots only; they are not the current accepted completion count.
- Current accepted working-window completion: 0/50.
- Current cursor: Window 01 acceptance remediation, then proceed in route order.

Completion gate: correct work window identified; real operation/implementation performed; visible result shown; workflow exercised; verification captured; controlling route additively updated. Otherwise status is WORK IN PROGRESS, BLOCKED, or INCONCLUSIVE.

Do not close or delete any prior window, file, commit, or history. Do not create document-only substitutes. Continue independent work where a platform/account blocker prevents a specific operation, and record only observed evidence.


## 12. Live workbench deployment and execution state (2026-12-15)

Additive record; all previous analysis and status snapshots remain unchanged and retained.

Observed live deliverable:
- URL: https://iris-50-window-workbench-zv1mcx.v2.appdeploy.ai/
- App ID: iris-50-window-workbench-zv1mcx
- Status: ready
- Backend health: {"status":"ok","service":"iris-50-window-workbench"}
- UI inspection: 50/50 work windows rendered; W01 selected; work evidence form, append-only history and acceptance gate visible.
- AppDeploy QA: zero frontend, network, and backend errors.

This constitutes a real deployed execution workbench, not a document-only artifact. It does not itself complete all 50 domain work packages. The W01 activity log has not yet been submitted through the UI because the browser automation session could not start (wallet balance insufficient). Therefore W01 remains WORK IN PROGRESS and the accepted count remains 0/50. Windows 02–50 remain NOT STARTED.
