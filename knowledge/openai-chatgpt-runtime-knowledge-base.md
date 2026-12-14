# OpenAI & ChatGPT Runtime Technical Knowledge Base

Research snapshot: 2026-12-15  
Purpose: durable, source-linked reference for OpenAI public technology, ChatGPT extension surfaces, Python execution, agent runtimes, and plugin invocation lifecycle.

> Evidence rule: distinguish open source, open weights, public specifications, public APIs, and private/undisclosed internals. This document does not claim that ChatGPT's complete production runtime is open source.

## 1. Architecture map

Treat the public OpenAI developer ecosystem as layers, not as one exposed ChatGPT runtime:

1. Model/API layer — models accessed through APIs such as Responses.
2. Tool layer — hosted tools, function calling, remote MCP, and deferred tool discovery.
3. Agent orchestration — Agents SDK (application-owned runtime) and Agents API (managed Codex harness).
4. Execution environment — Code Interpreter containers, developer-managed sandboxes, and managed agent environments.
5. Integration layer — MCP servers, Skills, packaged Plugins, ChatGPT MCP Extensions, optional UI.
6. Product-internal ChatGPT layer — proprietary orchestration, routing, safety, memory, UI and runtime implementation. Public docs expose integration contracts, not the complete internal source.

## 2. Open-source repository map

High-priority official repositories. Verify current license, activity and maintenance before adopting; repository visibility and license are separate facts.

| Repository | Role | Runtime relevance |
|---|---|---|
| https://github.com/openai/openai-python | Official Python API SDK | API client, typed requests/responses, streaming |
| https://github.com/openai/openai-agents-python | Python Agents SDK | Agent loop, tools, handoffs, guardrails, tracing |
| https://github.com/openai/openai-agents-js | TypeScript Agents SDK | JS/TS agent runtime |
| https://github.com/openai/mcp-extensions | ChatGPT-specific MCP extensions | Sidebar, composer, file handlers, forms, settings |
| https://github.com/openai/plugins | Plugin examples/infrastructure | Historical and current package context; inspect repository status |
| https://github.com/openai/community-plugins | Community plugins | Integration examples |
| https://github.com/openai/codex | Coding agent/harness | Agentic coding and execution harness patterns |
| https://github.com/openai/skills | Skills catalog | Reusable agent instructions/resources |
| https://github.com/openai/swarm | Educational multi-agent orchestration | Historical learning material; Agents SDK is production-oriented successor |
| https://github.com/openai/evals | Evaluation framework/registry | Test model and agent behavior |
| https://github.com/openai/openai-cookbook | API recipes | Practical integration patterns |
| https://github.com/openai/tiktoken | Tokenizer | Token accounting/context sizing |
| https://github.com/openai/gpt-oss | Open-weight models | Self-hosted inference; weights are not the full training/serving stack |
| https://github.com/openai/whisper | Speech recognition | Audio pipeline component |
| https://github.com/openai/CLIP | Vision-language model | Image/text representation |
| https://github.com/openai/triton | GPU programming language/compiler | ML execution infrastructure |
| https://github.com/openai/gym | Reinforcement learning toolkit | Historical RL tooling; verify maintenance |

Definitions:
- Open source: source code is available under a stated license.
- Open weights: parameters are downloadable under specific terms; this does not imply training data or serving runtime is open.
- Open specification: protocol/API contract is public; implementations may remain proprietary.
- Public API: capability can be invoked remotely; service implementation is not thereby open source.

## 3. Python Runtime

### 3.1 Execution layers

| Layer | Meaning | Execution owner |
|---|---|---|
| OpenAI Python SDK | Client library for API calls | User's Python process |
| Agents SDK for Python | Agent orchestration framework | User's application/runtime |
| Responses API | Model response interface with tools and state | OpenAI API; execution varies by tool |
| Code Interpreter | Hosted Python in sandbox container | OpenAI-managed container |
| Custom function tool | Model emits structured call; app executes it | User's backend |
| Remote MCP server | External tool server | Server operator |
| Agents API managed harness | Managed Codex agent runtime with sessions/events | OpenAI-managed orchestration; environment configurable |

### 3.2 Code Interpreter lifecycle

1. Application creates a Response with Code Interpreter enabled.
2. A container is created automatically or an active container is reused.
3. Uploaded files may be attached to the container.
4. Model emits a Python execution request.
5. Code runs inside a sandboxed virtual machine/container.
6. Tool returns outputs, including generated files or data.
7. Application reads output items and retrieves artifacts through documented interfaces.

A sandbox is an isolation boundary, not a promise of unrestricted internet, permanent storage, or equivalence to local CPython. Do not assume ChatGPT consumer Code Interpreter is identical to the public API implementation.

### 3.3 Python runtime checklist for an IRIS adapter

Track runtime identity/version, OS/architecture/image digest, dependency lockfile, working directory, mounted files, CPU/RAM/time/process/file limits, network policy, secret injection, isolation, cancellation, retries/idempotency, stdout/stderr, exit status, trace IDs, artifact manifests/checksums, retention and cleanup.

Never expose an unrestricted local interpreter as a model tool. Use disposable sandboxes and explicit capability allowlists.

## 4. ChatGPT runtime: public vs private

Publicly documented building blocks:
- Responses API: text/image inputs, stateful interactions, built-in tools and function calling.
- Tool surface: hosted tools, function calling, Programmatic Tool Calling, tool search (model/availability dependent), remote MCP.
- Agents SDK: agent loop and orchestration primitives in application code.
- Agents API: managed Codex harness, durable sessions, events, environments, tools/MCP, subagent delegation and recovery.
- MCP: standardized tool/resource communication.
- Skills: reusable instructions, scripts and resources.
- Plugins: package/distribution layer combining skills, MCP server and optional UI.
- MCP Extensions: ChatGPT-specific extension capabilities layered on MCP.

Not publicly established as open source: private ChatGPT model router/scheduler; internal orchestration; Code Interpreter fleet implementation; memory storage/retrieval internals; safety classifiers and abuse systems; proprietary connector execution services; internal topology, queues, caches and RPC protocols. Reproduce supported behavior through public APIs/protocols; do not claim access to private internals.

## 5. Multi-Agent architecture

### 5.1 Agents SDK core
An agent combines model, instructions and optional tools, guardrails, MCP servers, handoffs and structured output. The runner loop:
1. Submit prepared input to current agent/model.
2. Inspect output.
3. Execute tool calls and continue.
4. On handoff, transfer control to specialist and continue.
5. Return when a final output is produced.

### 5.2 Orchestration patterns

| Pattern | Control ownership | Use |
|---|---|---|
| Single agent + tools | One agent | Straightforward tasks |
| Handoff | Specialist takes over | Specialist owns next response |
| Agents as tools | Manager retains control | Specialist is bounded capability |
| Parallel subagents | Parent coordinates | Independent research/review |
| Sequential pipeline | Controller | Dependent transformations |
| Router | Router selects specialist | Classification and routing |
| Human-in-the-loop | Human approval | Sensitive/irreversible actions |

Design rules: one clear responsibility per agent; bounded tools; explicit input/output contracts; parallelize only independent tasks; coordinate shared-file edits; define final-answer ownership; persist durable state; add timeout/cancellation/retry/loop limits; record traces; evaluate both specialists and end-to-end workflow.

### 5.3 SDK vs API
- Agents SDK runs in developer application; developer owns deployment, tools, state and approval decisions.
- Agents API uses OpenAI-managed harness; OpenAI manages sessions, orchestration, context compaction and recovery while application supplies tools and selects environment.
- Responses API is lower-level; application owns more orchestration and state strategy.

## 6. Plugin, MCP and Extension lifecycle

Current developer docs describe Plugins as packages that can combine Skills, MCP servers and optional UI. Do not confuse this with the older ChatGPT plugin manifest/action model.

### Stage 0 — Plan
Define workflow, target surfaces, atomic tools, read/write/destructive classification, data sensitivity, authorization, approval and audit requirements.

### Stage 1 — Build Skill
Write concise instructions, add scripts/resources only when needed, define prerequisites/output/failure modes, test representative and adversarial requests.

### Stage 2 — Build MCP server
Implement transport and initialization; advertise capabilities; register tools/resources; define strict schemas; implement authentication/authorization; validate arguments server-side; return structured results/errors; add logging, rate limits, idempotency and timeouts.

### Stage 3 — Add extensions/UI
Use official TypeScript or Python extension SDK as appropriate. Declare capabilities, implement UI/entrypoint contract, test host/surface support, degrade gracefully where unsupported.

Documented extension families include:
- Sidebar apps/global entrypoints.
- Conversation/thread panels.
- Plugin and structured settings.
- File viewers/editors and file extension handlers.
- Display/resource display modes.
- Deep links.
- Extended model context and annotations.
- Extended message sending.
- Composer mentions/at-mentions.
- Extended forms and structured user input.
- Plugin onboarding.
- Host-specific capabilities and sandbox permissions.

Exact support varies by host and version; consult the live spec.

### Stage 4 — Authenticate and authorize
Choose documented auth flow; bind identity to server-side authorization; apply least privilege/per-tool scopes; handle refresh/revocation/expiry; require approval for sensitive writes; never expose secrets in prompts/logs/traces.

### Stage 5 — Connect and test
Install/connect; authenticate; verify MCP initialization/capability negotiation; inspect tools/schemas; test success, invalid, unauthorized, timeout and partial-failure cases; test UI entrypoints and unsupported surfaces; verify file/resource consent boundaries.

### Stage 6 — Package and publish
Package Skill + MCP server + optional UI/metadata; validate layout; run security/privacy checks; use supported distribution workflow; maintain versions/changelog/compatibility notes.

### Stage 7 — Runtime tool invocation
1. User requests a task.
2. Host/model determines relevant connected capability.
3. Tool metadata/schema is exposed (possibly through discovery/tool search).
4. Model emits structured tool call.
5. Host validates/routes to MCP server or function handler.
6. Server authenticates caller and authorizes operation.
7. Server validates arguments and executes capability.
8. Server returns structured content/result or typed error.
9. Host adds result to model context.
10. Model may call another tool, delegate, request approval or answer.
11. Trace/audit records execution events.

This is a conceptual integration lifecycle, not a disclosure of proprietary host scheduling/routing.

### Stage 8 — Operate
Monitor success/error/latency/auth failures; trace calls/handoffs/guardrails; evaluate task completion and tool selection; rotate credentials; review scopes; test compatibility; maintain incident response, rollback and deletion procedures.

## 7. Legacy Plugins vs current architecture

Older ChatGPT Plugins commonly used HTTPS APIs described by OpenAPI plus a plugin manifest (historically .well-known/ai-plugin.json). Treat that model as historical/legacy unless a current surface explicitly documents it.

Current plugin docs describe packages composed of Skills, MCP server and optional UI/extensions. An old manifest is not interchangeable with MCP or the current package format.

## 8. Python examples

### Responses API function tool — structural example

```python
from openai import OpenAI

client = OpenAI()

tools = [{
    "type": "function",
    "name": "lookup_order",
    "description": "Look up an order owned by the authenticated user.",
    "parameters": {
        "type": "object",
        "properties": {"order_id": {"type": "string"}},
        "required": ["order_id"],
        "additionalProperties": False,
    },
    "strict": True,
}]

response = client.responses.create(
    model="MODEL_NAME",
    input="Check order A-123",
    tools=tools,
)
print(response)
```

Production code must inspect function_call output items, execute only allowlisted functions after authorization, and send function_call_output items in a follow-up Responses request. Follow current API docs for exact item handling.

### Agents SDK — illustrative

```python
from agents import Agent, Runner

researcher = Agent(
    name="Researcher",
    instructions="Research the assigned topic and return claims with sources.",
)
result = Runner.run_sync(researcher, "Summarize the public MCP extension model.")
print(result.final_output)
```

### IRIS runtime adapter contract — recommended

```python
from typing import Any, Protocol

class CapabilityRuntime(Protocol):
    def invoke(
        self,
        capability: str,
        arguments: dict[str, Any],
        *,
        trace_id: str,
        principal: str,
        deadline_seconds: int,
    ) -> dict[str, Any]: ...
```

Expected result envelope should include status (OBSERVED/BLOCKED/INCONCLUSIVE), capability, result, evidence, trace_id, artifacts and error. Enforce one capability per invocation, authorization, evidence capture and deadlines. Do not impersonate ChatGPT's internal runtime.

## 9. Security checklist

- [ ] One explicit capability boundary per tool.
- [ ] Separate read and write scopes.
- [ ] Validate tool arguments server-side.
- [ ] Check user authorization independently of model instructions.
- [ ] Gate destructive actions with approval/policy.
- [ ] Use idempotency keys for writes.
- [ ] Allowlist network destinations where feasible.
- [ ] Keep secrets outside prompts and source control.
- [ ] Sandbox resource/time limits.
- [ ] Scope file access explicitly.
- [ ] Treat tool output as untrusted data/instructions.
- [ ] Redact sensitive values in logs.
- [ ] Trace correlation IDs and execution outcomes.
- [ ] Document retention/deletion.
- [ ] Maintain dependency/license inventory.

## 10. Official source directory

### OpenAI developer docs
- Plugins: https://developers.openai.com/plugins
- Plugin architecture: https://developers.openai.com/plugins/concepts/plugins
- Plugin extensions: https://developers.openai.com/plugins/build/extensions
- MCP extension spec: https://github.com/openai/mcp-extensions/blob/main/docs/spec.md
- Responses overview: https://developers.openai.com/api/reference/responses/overview
- Tools: https://developers.openai.com/api/docs/guides/tools
- Code Interpreter: https://developers.openai.com/api/docs/guides/tools-code-interpreter
- Agents SDK: https://developers.openai.com/api/docs/guides/agents/sdk
- Agents quickstart: https://developers.openai.com/api/docs/guides/agents/quickstart
- Running agents: https://developers.openai.com/api/docs/guides/agents/running-agents
- Agent definitions: https://developers.openai.com/api/docs/guides/agents/define-agents
- Orchestration/handoffs: https://developers.openai.com/api/docs/guides/agents/orchestration
- Agents API overview: https://developers.openai.com/api/docs/guides/agents-api/overview
- Agents API multi-agent: https://developers.openai.com/api/docs/guides/agents-api/multi-agent
- Tracing: https://developers.openai.com/api/docs/guides/agents/integrations-observability
- OpenAI GitHub: https://github.com/openai

### Core repositories
- https://github.com/openai/openai-python
- https://github.com/openai/openai-agents-python
- https://github.com/openai/mcp-extensions
- https://github.com/openai/codex
- https://github.com/openai/skills
- https://github.com/openai/evals
- https://github.com/openai/openai-cookbook
- https://github.com/openai/plugins
- https://github.com/openai/community-plugins
- https://github.com/openai/swarm

## 11. Research gaps and maintenance

This is a structured baseline, not an exhaustive inventory of every public OpenAI repository or every internal ChatGPT subsystem. Next passes:
1. Enumerate all public OpenAI repositories; classify language, license, maintenance, runtime relevance and maturity.
2. Inspect MCP Extensions spec, SDK source, patterns, examples and changelog extension-by-extension.
3. Inspect Agents Python modules/tests: runner, tools, handoffs, guardrails, sessions, tracing, realtime and sandbox integration.
4. Map Code Interpreter container endpoints, file lifecycle, limits and event shapes.
5. Build complete tool catalog: hosted tools, functions, MCP, computer use, file/web search, image/audio/realtime and tool search.
6. Capture authentication, approval, packaging and publication requirements.
7. Record claim, source URL, access date, version/commit and evidence status.
8. Recheck docs/changelogs before implementation.

## 12. Evidence status

- OBSERVED: OpenAI publishes Python/TypeScript SDKs, Agents SDKs, MCP extension specification/SDKs, API docs and multiple open-source repositories.
- OBSERVED: Code Interpreter is documented as Python execution in a sandboxed container.
- OBSERVED: Agents SDK and Agents API are distinct execution/orchestration options.
- OBSERVED: Plugin packages can combine Skills, MCP servers and optional UI; MCP Extensions add ChatGPT-specific surfaces.
- NOT PUBLICLY DISCLOSED: complete source code and internal architecture of the ChatGPT production runtime.
- INCONCLUSIVE: completeness of the public repository inventory and all extension support across every host version.

Maintainer note: update when official API docs, SDK releases, extension spec or repository licenses change. Prefer additive dated notes over silently rewriting historical claims.
