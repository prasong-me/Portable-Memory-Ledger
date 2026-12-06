# Research Project: Local Working Toolkit for OpenAI Integration

> **Status:** RESEARCH PROPOSAL / NOT IMPLEMENTED / NOT TESTED  
> **Authority:** Owner-provided requirements in the current project discussion.  
> **Target:** A reusable local working toolkit that assists AI work through OpenAI-compatible integration surfaces. It is not an internal PML subsystem and must not become a second authoritative controller.

## 1. Research objective

Research, design, and validate a local toolkit that lets an AI assistant invoke reusable checks and working utilities based on three owner-defined rule groups:

1. **15 Principles** — system, architecture, data, state, evidence, identity, provenance, relationship, history, and lifecycle governance.
2. **17 Strict Rules** — AI conduct and operating constraints covering response behavior, execution, evidence integrity, preservation, continuity, and status reporting.
3. **Network Rules** — the six named concepts and the Forward 6 / Backward 6 network-check sets described below.

The toolkit is intended to assist work across OpenAI/ChatGPT and external projects or repositories. It must remain portable and must not own or silently replace the state, data, controller, or authority of any system it works with.

## 2. Owner-provided requirements

### 2.1 15 Principles

The following names and order are preserved from the owner-provided list:

1. Evidence over Assumption
2. Reuse First
3. Integrate Before Replace
4. Replace Only With Evidence
5. Build Only When Necessary
6. Preserve Identity
7. Preserve Provenance
8. Preserve Relationships
9. Preserve History
10. Separate Task State From Execution State
11. Separate Execution From Evidence
12. Separate Deployment From Testing
13. No Fabricated Capability
14. No Duplicate Controller
15. No Unsupported Completion Claim

Declared scope: System / Architecture / Data / State / Evidence / Identity / Provenance / Relationship / History / Lifecycle.

The repository currently contains the owner-provided 15-item list at `project-state/15_PRINCIPLES.md`. Its presence records the principles; it does not prove that enforcement has been implemented.

### 2.2 17 Strict Rules

The owner supplied the following operating rules:

1. Answer directly and stay on the requested subject.
2. Provide a complete answer in one response where reasonably possible; do not split unnecessarily.
3. Do not ask the user to repeat or answer avoidable follow-up questions.
4. Do not make the user repeat work or re-enter information already available.
5. Perform work with available tools when authorized, rather than only describing how.
6. Do not invent facts, evidence, file contents, source code, execution status, or system capabilities.
7. Keep information statuses distinct.
8. Never claim success, verification, or testing without evidence.
9. Do not create replacement frameworks, controllers, architectures, or mechanisms over existing ones without authority and evidence.
10. Preserve continuity, relevant history, and existing work.
11. Preserve original material; do not alter, delete, or change its meaning without authorization.
12. Inspect existing material before changing it.
13. Prefer Reuse → Integrate → Replace when evidence supports replacement → Build only when necessary.
14. Report tool, permission, and capability limitations accurately.
15. Do not transfer work to the user when the AI can perform it itself.
16. Do not distort the source meaning.
17. **No recoverable complete original wording is currently available for this rule. Do not reconstruct or invent it.**

Declared scope: AI / AI Response / Interpretation / Data Handling / Execution / Tool Use / Status Reporting / Change Operation / Interaction with Original System.

### 2.3 Evidence and recovery status vocabulary

The toolkit's research and reporting model must preserve these distinctions:

- `OBSERVED`: directly observed in a source, tool result, or test output.
- `REPORTED`: stated by a person or source, not independently verified.
- `VERIFIED`: checked against defined evidence or acceptance criteria.
- `PROPOSED`: a candidate idea, not an established system fact.
- `IMPLEMENTED`: a change has actually been made.
- `TESTED`: a test was actually executed; the result must be retained.
- `AUTHORIZED`: the required permission or approval exists.
- `NOT VERIFIED`: available evidence does not establish the claim.

Also preserve the distinctions among `Original`, `Historical`, `Recovery`, `Candidate`, and `Proposed`; and, for recovery work:

- `QUOTED`: exact text taken from an available original source.
- `DERIVED`: a summary, interpretation, or analysis.
- `NOT_RECOVERED`: the original content is not available.
- A derived statement must never be relabeled as quoted.
- A filename alone is not evidence that file contents have been read.

### 2.4 Network Rules

Owner-provided network concepts:

1. Forward 6
2. Backward 6
3. Structure
4. Capability
5. Occurrence
6. A possible label, “Trace / Log Preservation”, was mentioned but explicitly identified as lacking recovered source evidence. It is **NOT VERIFIED as a canonical sixth principle name** and must not be treated as owner-approved canonical wording.

Forward / Backward comprise these twelve named entries:

- Forward 1, Forward 2, Forward 3, Forward 4, Forward 5, Forward 6
- Backward 1, Backward 2, Backward 3, Backward 4, Backward 5, Backward 6

The owner clarified that Forward 6 / Backward 6 concern network and log/trace completeness, not only a task trace chain. Structure, Capability, and Occurrence distinguish what the structure supports, what capabilities are supported, and what actually occurred.

**Unresolved:** the detailed original definitions and acceptance checks for each Forward and Backward item have not been supplied in this project record. Do not invent their semantics.

## 3. Intended product boundary

### 3.1 What this is

A **Local Working Toolkit**: a collection of callable, reusable tools that assist an AI with analysis, inspection, validation, traceability checks, evidence handling, and carefully authorized work against external systems.

It is an assistant-side work aid, not a new PML internal runtime and not an independent source of truth.

### 3.2 What this is not

- Not a replacement for PML's future database, event ledger, or execution controller.
- Not a second controller that competes with a target system's existing controller.
- Not an autonomous agent with blanket write permissions.
- Not a claim that OpenAI or ChatGPT can directly access a process running on the user's device without a supported connection path.
- Not an implementation authorization for repository writes, deployments, paid services, or external changes.

### 3.3 Authority boundary

The toolkit may inspect and propose. It may perform only the operations explicitly exposed and authorized by the host and the target system. The target system remains authoritative for its own data and execution state. The toolkit must retain source references and operation results rather than declaring its own output to be authoritative evidence.

## 4. Technical research findings

Research checked against official or primary documentation on 2026-12-07.

### 4.1 OpenAI / ChatGPT integration

**Observed from OpenAI documentation:**

- The current ChatGPT app-development direction is the Apps SDK built on the Model Context Protocol (MCP), rather than assuming the retired/legacy plugin model. The Apps SDK documentation describes tools and optional in-ChatGPT interfaces. [OpenAI Apps SDK overview](https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk)
- ChatGPT can connect to custom MCP servers to use their tools. The current help documentation says ChatGPT does not connect directly to a local MCP server; a server on a private network or developer machine needs a supported Secure MCP Tunnel path. Availability and permissions vary by ChatGPT workspace/plan. [Connecting custom MCP servers](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
- For an application that calls OpenAI APIs itself, function calling / tool calling is a separate integration pattern: the application receives a tool call, executes its own code, and returns the result to the model. [Function calling guide](https://developers.openai.com/api/docs/guides/function-calling)
- Responses API can also use remote MCP tools and other built-in or custom tools. [Using tools](https://developers.openai.com/api/docs/guides/tools)

**Research implication:** distinguish two connection targets in the project plan:
1. **ChatGPT app connection:** MCP server exposed through a supported remote/tunnel connection, with Apps SDK used if an in-chat UI is needed.
2. **Own OpenAI API client:** Python application calls the OpenAI API and implements function/tool-call execution itself.

These are not interchangeable deployment modes. A local Python server by itself does not prove that ChatGPT can reach it.

### 4.2 Python, FastAPI, and MCP

**Observed from the official MCP Python SDK documentation:**

- The current Python SDK documentation identifies v2 as its stable line and states Python 3.11+ as a requirement. Version 2 changes APIs compared with v1, so version pinning and migration awareness are necessary. [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/)
- The SDK supports standard transports including stdio and Streamable HTTP. Its current server-running guidance identifies stdio for local servers and Streamable HTTP for network-accessible deployments; SSE is described as superseded for new work. [Running an MCP server](https://py.sdk.modelcontextprotocol.io/run/)
- The SDK can return a Starlette ASGI application that can be hosted by FastAPI or another ASGI server. When mounting the MCP application inside a larger app, the host application's lifespan must manage the MCP session manager correctly. [ASGI integration](https://py.sdk.modelcontextprotocol.io/run/asgi/)

**Research implication:** Python is a credible primary implementation/runtime candidate for the rule-checking and local-tool logic. FastAPI is a candidate HTTP/API host, not itself the rule engine or an additional controller. A direct stdio MCP mode may be simpler for local host integrations; Streamable HTTP is relevant where a supported remote connection is needed.

### 4.3 JavaScript runtime without Node.js as the required runtime

**Observed from Deno documentation:**

- Deno is an open-source JavaScript, TypeScript, and WebAssembly runtime.
- Deno provides secure-by-default permission controls and supports many Node.js and npm compatibility surfaces, while documenting compatibility limitations. [Deno runtime overview](https://docs.deno.com/runtime/index)
- Deno documents Node.js compatibility, including built-in modules and npm packages, but also notes partial APIs and native-addon caveats. [Node/npm compatibility](https://docs.deno.com/runtime/fundamentals/node/)

**Research implication:** Deno is a candidate JavaScript runtime if a separate JavaScript/TypeScript process is justified. It is not yet selected or proven necessary. The project must compare Deno against the actual requirements and avoid adding a second runtime merely for fashion or duplication.

## 5. Candidate architecture for research (PROPOSED, not approved)

A Python-first design is the lowest-complexity candidate:

- **Python toolkit core:** implement reusable validation and inspection functions for the three rule groups.
- **MCP adapter:** expose selected functions as tools to an MCP-compatible host.
- **FastAPI adapter (optional):** host HTTP endpoints and, if technically justified, the MCP Streamable HTTP endpoint in one ASGI application.
- **OpenAI connection adapter:** support either ChatGPT Apps/MCP connectivity or an application-owned OpenAI API tool-calling loop, with the two paths documented separately.
- **JavaScript runtime (optional Deno candidate):** only for a demonstrated JS/TS-specific need, such as an independent local UI or utility. It must not duplicate Python's rule engine, own canonical state, or become a competing controller.
- **External targets:** repositories, files, APIs, or other systems remain owners of their own canonical records and state.

### 5.1 Avoiding duplicate controllers

There should be one clearly identified execution authority for each target operation. The toolkit may validate permissions and prepare requests, but it must not override the target's controller or independently mark the target task complete.

### 5.2 Avoiding duplicate rule implementations

The rule definitions should be represented once as versioned source data or a single authoritative rule package. Python and any optional JavaScript adapter should call or consume the same rule contract rather than maintaining divergent copies. The mechanism for cross-runtime reuse is an open research item.

### 5.3 Local-first and network boundary

- Default to loopback/local access and least privilege.
- Do not expose a local service publicly by default.
- If ChatGPT needs to reach a local MCP server, evaluate the supported Secure MCP Tunnel path and its security implications.
- Separate read-only tools from write-capable tools.
- Require explicit authorization for destructive, externally visible, security-sensitive, or irreversible actions.
- Keep secrets out of source files, logs, and tool outputs.

## 6. Research questions and unresolved decisions

1. Is the primary host ChatGPT Apps/MCP, an application using the OpenAI API, or both?
2. Which exact local host environments must be supported (desktop app, command-line host, browser-based host, or other)?
3. Does v1 need FastAPI, or can stdio MCP satisfy the first local-use case with less infrastructure?
4. What specific responsibility, if any, requires a separate JavaScript runtime? Is Deno the preferred candidate after compatibility and security testing?
5. Which operations are read-only, which may write, and what authorization gate applies to each?
6. What are the original detailed definitions and acceptance criteria for Forward 1–6 and Backward 1–6?
7. What source can recover the missing canonical wording for Network item 6 and Strict Rule 17?
8. How should the 15 Principles, 17 Strict Rules, and Network Rules be represented as versioned, testable rule data without changing their original meaning?
9. What minimum evidence format proves an operation occurred, was tested, or was authorized?
10. What is the minimum viable scope that demonstrates useful work without creating duplicate controllers or unnecessary services?

These questions remain open; this document does not silently decide them.

## 7. Proposed research work packages

| ID | Work package | Research output | Status |
|---|---|---|---|
| R01 | OpenAI integration modes | ChatGPT Apps/MCP vs API function calling comparison | PROPOSED |
| R02 | Local MCP connection | stdio, Streamable HTTP, Secure MCP Tunnel constraints | PROPOSED |
| R03 | Python/FastAPI fit | Minimal host design, lifecycle and ASGI integration constraints | PROPOSED |
| R04 | JavaScript runtime evaluation | Deno suitability, compatibility and necessity assessment | PROPOSED |
| R05 | Rule representation | Versioned rule source, status vocabulary, validation contracts | PROPOSED |
| R06 | Network rule recovery | Original definitions and per-item acceptance criteria | BLOCKED: source definitions unavailable |
| R07 | Security and permissions | Local binding, authentication, authorization, secret handling, write gates | PROPOSED |
| R08 | Prototype and verification plan | Minimal read-only prototype and reproducible tests | NOT STARTED |

Work packages may proceed in parallel where dependencies permit. No implementation is implied by this plan.

## 8. Acceptance criteria for a future prototype

A prototype should not be called complete until evidence demonstrates all applicable criteria:

1. The selected OpenAI integration path is connected using its documented and authorized method.
2. A host can discover the intended tools and invoke them with validated inputs.
3. The 15 Principles and 17 Strict Rules are preserved as separate rule groups and are not conflated.
4. Network Forward/Backward entries remain distinct; no missing item definitions are invented.
5. The tool output distinguishes OBSERVED, REPORTED, VERIFIED, PROPOSED, IMPLEMENTED, TESTED, AUTHORIZED, and NOT VERIFIED accurately.
6. An original source is preserved and linked; DERIVED output is never presented as QUOTED original content.
7. Read-only and write-capable operations are visibly distinguished, with authorization checks for writes.
8. A failed, denied, or unverified operation is reported as such; no unsupported completion claim is emitted.
9. The toolkit does not create a competing controller or overwrite the target system's authoritative state.
10. Local-only operation and any remote/tunnel exposure are separately tested and documented.
11. If Deno is included, a test demonstrates the specific function it provides and confirms it does not duplicate the Python rule engine.
12. Tests are repeatable and their actual outputs are retained as evidence.

## 9. Risks and controls

| Risk | Control |
|---|---|
| Treating “plugin” as a legacy interface that no longer matches current integration | Research Apps SDK and MCP first; retain API function calling as a distinct option |
| Assuming ChatGPT can directly access localhost | Document and test the supported tunnel/remote path |
| Running Python and JavaScript services that duplicate logic | Python-first; add Deno only for a proven separate responsibility |
| Confusing FastAPI with the rule engine or controller | Keep API hosting, rule evaluation, and target-system authority separate |
| Inventing missing rule definitions | Preserve NOT VERIFIED / NOT RECOVERED gaps |
| AI claims execution without evidence | Record tool invocation, result, actor, timestamp, and verification outcome |
| Local service becomes exposed or over-privileged | Loopback default, least privilege, explicit write gates, no public exposure by default |
| Version drift in MCP SDK or OpenAI interfaces | Pin dependencies and record tested versions in any future implementation |

## 10. Current status and change boundary

- **OBSERVED:** the repository working branch contains the existing PML working-state record and the 15 Principles source file.
- **REPORTED:** the owner supplied the 17 Strict Rules and Network Rules in the current project discussion.
- **PROPOSED:** a Python-first local working toolkit with OpenAI integration through MCP/Apps SDK and/or API function calling.
- **PROPOSED:** FastAPI as an optional ASGI/API host.
- **PROPOSED / NOT SELECTED:** Deno as a possible JavaScript runtime where a separate JS/TS responsibility is demonstrated.
- **NOT VERIFIED:** exact original definitions for each Forward/Backward item, canonical Network item 6 wording, and complete original wording for Strict Rule 17.
- **NOT IMPLEMENTED:** no toolkit, MCP server, FastAPI service, Deno process, or OpenAI connection is created by this research document.
- **NOT TESTED:** no local runtime, host connection, tunnel, or end-to-end tool call has been executed as part of this document.

This is a research baseline only. It does not authorize deployment, external exposure, account changes, paid services, or implementation.

## 11. Primary sources

1. OpenAI, Building with the Apps SDK: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
2. OpenAI, Connecting custom MCP servers in ChatGPT: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
3. OpenAI API, Function calling: https://developers.openai.com/api/docs/guides/function-calling
4. OpenAI API, Using tools: https://developers.openai.com/api/docs/guides/tools
5. MCP Python SDK, current documentation: https://py.sdk.modelcontextprotocol.io/
6. MCP Python SDK, Running a server: https://py.sdk.modelcontextprotocol.io/run/
7. MCP Python SDK, ASGI integration: https://py.sdk.modelcontextprotocol.io/run/asgi/
8. Deno, Runtime overview: https://docs.deno.com/runtime/index
9. Deno, Node.js and npm compatibility: https://docs.deno.com/runtime/fundamentals/node/

---
End of research proposal.
