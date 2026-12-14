# IRIS Knowledge Note: Token-Free On-Demand HTML Execution Clients

Research date: 2026-12-15  
Status: researched design guidance; no deployment or live integration test performed.  
Scope: consolidate this conversation's findings and add current primary-source documentation about browser-hosted clients and one-shot execution without OpenAI model-token consumption.

## 1. Executive decision

**Preferred candidate: Cloudflare Static Assets + Cloudflare Workers, with IRIS remaining the owner of durable state, authorization policy, and workflow control.**

This is the strongest fit when the goal is an independently hosted HTML client that invokes a bounded computation on demand without calling an OpenAI model. It separates the user interface, request-time compute, and IRIS control/state responsibilities. It does not imply zero infrastructure cost: Workers have free-tier limits and paid usage pricing.

Use browser-local JavaScript instead of a Worker when the computation can safely run entirely on the user's device and does not require protected credentials, shared state, or trusted server-side authority.

Do not choose an OpenAI MCP App as the primary standalone execution host. MCP Apps are a UI surface delivered by an MCP server and rendered by a compatible host (including ChatGPT); they are useful when the workflow specifically needs an in-conversation UI, but they do not replace an independently controlled web host or guarantee that model use is token-free.

## 2. Requirement interpretation

The request in this conversation is for:
- An HTML/web-hosted client.
- A user-triggered, one-off/on-demand execution.
- No OpenAI model call for ordinary deterministic processing.
- Clear separation between UI and compute.
- Maximum control and benefit for the IRIS owner.
- Preserve IRIS as the authority for durable state and workflow policy; external hosting is an adapter/execution capability, not a replacement for IRIS core.

Important distinction:
- **Zero OpenAI tokens** means the workflow does not invoke an OpenAI model.
- **Zero infrastructure cost** is a different claim. Hosting, compute, storage, network, or third-party services may still have quotas, limits, or charges.
- A hosted static HTML page can be free to serve while its dynamic API/compute endpoint has separate limits or costs.

## 3. Options compared

| Option | What it does | OpenAI token use | Cost/limits | Fit |
|---|---|---:|---|---|
| Browser-local HTML + JavaScript | Executes deterministic logic in the visitor's browser | None if no model/API is called | Hosting may be free; uses client device resources; no trusted server-side secrets | Best for small, local, stateless calculations |
| Cloudflare Static Assets + Workers | Hosts HTML/CSS/JS and invokes server-side code on request | None unless Worker explicitly calls an LLM API | Static asset requests are free/unlimited under documented standard behavior; Workers Free has request/CPU limits; paid plan starts at USD 5/month | **Best general-purpose candidate for IRIS external execution client** |
| Hugging Face Static Spaces | Hosts static web assets | None if no model is called | Static Spaces are free; compute-backed Spaces and upgraded hardware have separate plan/pricing rules | Good for demos and static UI; weaker default for a controlled production API |
| Hugging Face compute Spaces | Runs Gradio/Docker applications and server-side compute | None unless the app calls a model API | Hardware and plan requirements apply; paid upgrades are available | Useful for ML demos or model-serving experiments, not the default minimal-cost IRIS adapter |
| OpenAI MCP Apps / ChatGPT UI | MCP tool returns HTML UI rendered inside a compatible host | UI itself is not a model; however, model-mediated tool selection/workflow can consume model tokens | Requires an MCP server and compatible host; host controls rendering/invocation | Best when the user specifically wants UI inside ChatGPT, not as IRIS's independent web host |
| Self-hosted FastAPI or other HTTP backend | Developer-controlled API server, optionally paired with HTML client | None unless backend calls a model | Compute/hosting/operations are the operator's responsibility | Strong alternative when IRIS needs full infrastructure control or already operates a suitable host |

## 4. Primary-source findings

### 4.1 Cloudflare Static Assets
Cloudflare Workers Static Assets can serve HTML, CSS, images, and other static files to browsers and can be deployed alongside a Worker.  
Source: https://developers.cloudflare.com/workers/static-assets/

Cloudflare's billing documentation states that requests served as static assets are free and unlimited, while requests invoking Worker code are billed under Workers pricing.  
Source: https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/

### 4.2 Cloudflare Workers pricing and limits
The current Workers pricing documentation describes:
- Workers Free: 100,000 requests per day and 10 ms CPU time per invocation.
- Workers Paid: minimum USD 5/month, with included monthly request/CPU allowances and additional usage pricing.
- Static asset requests are free and unlimited under the documented standard static-asset path.
- Workers have execution/resource limits; the free tier is not an unlimited compute service.

Sources:
- https://developers.cloudflare.com/workers/platform/pricing/
- https://developers.cloudflare.com/workers/platform/limits/

Design implication: serve the UI as static assets and route only actual computation requests through the Worker. Avoid assuming that every request is free simply because the HTML itself is free to serve. Configure spending limits and monitor usage before production adoption.

### 4.3 Hugging Face Spaces
Hugging Face documents Static Spaces as free for everyone. Compute-backed Gradio or Docker Spaces have distinct plan/hardware requirements. The documentation lists CPU Basic at no hourly hardware charge, while noting that creating a compute-backed Space requires a paid plan; GPU and upgraded hardware are separately priced.

Sources:
- https://huggingface.co/docs/hub/en/spaces-overview
- https://huggingface.co/docs/huggingface_hub/guides/manage-spaces
- https://huggingface.co/pricing

Design implication: suitable for public demos and static front ends; do not conflate free static hosting with free always-on server compute.

### 4.4 OpenAI MCP Apps
OpenAI's MCP server/UI quickstart documents a server-backed MCP capability plus an optional HTML UI rendered in an iframe inside ChatGPT. The UI communicates with the host using the MCP Apps bridge. The UI is optional and the MCP tools should remain useful without it.

Sources:
- https://developers.openai.com/plugins/build/app-quickstart
- https://developers.openai.com/plugins/build/chatgpt-ui
- https://apps.extensions.modelcontextprotocol.io/api/index.html

Design implication: MCP Apps are a portable UI pattern for compatible MCP hosts, not a standalone public web-hosting or zero-token compute guarantee. Use this path only when the ChatGPT/Codex in-context interface is itself a requirement.

### 4.5 OpenAI token boundary
A deterministic HTML/JavaScript or Worker operation does not consume OpenAI model tokens merely by running. OpenAI tokens are involved only if the workflow actually sends model input to an OpenAI model/API (or uses another model-backed service). Infrastructure charges and third-party API charges remain separate.

## 5. Recommended responsibility boundaries for IRIS

Preserve one capability per node. These are separate responsibilities, not a merged IRIS core:

1. **HTML Client capability** — presents input/output and initiates a request; no privileged secrets.
2. **On-demand Execution capability** — performs one bounded deterministic operation per request; returns a structured result.
3. **IRIS Runtime capability** — remains the authority for workflow lifecycle, durable state, policy, and orchestration.
4. **Authentication/Authorization capability** — validates identity and permission at the trusted server boundary.
5. **Audit/Evidence capability** — records request ID, capability identity, result status, timing, and evidence required by IRIS.

The hosting provider is an external infrastructure dependency. It does not become the owner of IRIS state or replace iris-core-runtime or LoopController.

## 6. Recommended request lifecycle

1. User opens the static HTML client.
2. Client collects the minimum request payload.
3. Client submits one HTTPS request to the execution endpoint.
4. Endpoint validates identity, authorization, input schema, and allowed capability.
5. Endpoint performs only the assigned bounded computation.
6. Endpoint returns a structured response with status, result, request/trace identifier, and error details where applicable.
7. IRIS receives/records the result according to its own state and workflow rules.
8. Client renders the returned result.
9. No OpenAI model is called unless the requested capability explicitly requires AI.

This is a recommended design lifecycle, not an observed deployment.

## 7. Security and ownership principles

- Never place GitHub PATs, OpenAI API keys, or other privileged secrets in browser HTML/JavaScript.
- Keep server-side credentials in the trusted execution environment's secret store.
- Authenticate and authorize every protected operation at the backend; hiding a button in the UI is not authorization.
- Validate request schemas and enforce a capability allowlist.
- Apply request-size, CPU/time, rate, and spending limits.
- Use idempotency/request identifiers where retries could duplicate writes.
- Keep durable IRIS state in the IRIS-controlled data/runtime layer; use external provider storage only when explicitly assigned.
- Log outcomes without exposing secrets or unnecessary personal data.
- Treat provider quotas, outages, retention, and pricing as external dependencies.
- Do not claim deployment, activation, or successful IRIS integration until a real test verifies it.

## 8. Decision

**Primary candidate:** Cloudflare Static Assets + Workers.

**Why:** independent hosting, separate static UI and request-time compute, no inherent OpenAI model dependency, and documented free/paid usage boundaries.

**Fallbacks:**
- Browser-local JavaScript for calculations that need no server authority or shared state.
- Self-hosted FastAPI/HTTP endpoint where IRIS already has trusted infrastructure and wants to own the compute environment.
- Hugging Face Static Spaces for demos or public static interfaces.
- OpenAI MCP Apps only for a ChatGPT/Codex embedded UI use case.

This is a design recommendation based on public documentation, not a measured cost benchmark or a live deployment test.

## 9. Evidence and unresolved work

Observed from public documentation:
- Cloudflare supports static assets alongside Worker code.
- Cloudflare documents separate static-asset and Worker billing behavior and free/paid limits.
- Hugging Face distinguishes free Static Spaces from compute-backed Spaces and hardware upgrades.
- OpenAI documents optional HTML UI returned by MCP servers and rendered in ChatGPT.
- MCP Apps is a host-rendered UI standard; the UI does not itself establish that the surrounding model workflow is token-free.

Not yet observed:
- No Cloudflare account/project was provisioned or deployed in this task.
- No Worker endpoint was invoked or load-tested.
- No IRIS Runtime integration was attempted.
- No real request/response latency, cost, concurrency, or persistence test was performed.
- No security review of a production configuration was performed.

Next safe validation steps:
1. Create a disposable Cloudflare test project with a static page and one deterministic Worker endpoint.
2. Verify a single request/response without any OpenAI API call.
3. Measure actual request count, CPU time, latency, and billed usage.
4. Test authentication, schema validation, rate limiting, and spending limits.
5. Integrate through one separately identified IRIS adapter capability only after the isolated test passes.
6. Preserve IRIS runtime/state ownership and record test evidence before any production decision.

## 10. Source index

- Cloudflare Static Assets: https://developers.cloudflare.com/workers/static-assets/
- Cloudflare Static Assets billing: https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/
- Cloudflare Workers pricing: https://developers.cloudflare.com/workers/platform/pricing/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Hugging Face Spaces overview: https://huggingface.co/docs/hub/en/spaces-overview
- Hugging Face Spaces management: https://huggingface.co/docs/huggingface_hub/guides/manage-spaces
- Hugging Face pricing: https://huggingface.co/pricing
- OpenAI MCP server and UI quickstart: https://developers.openai.com/plugins/build/app-quickstart
- OpenAI MCP UI guide: https://developers.openai.com/plugins/build/chatgpt-ui
- MCP Apps API documentation: https://apps.extensions.modelcontextprotocol.io/api/index.html

---
Related knowledge: `knowledge/openai-chatgpt-runtime-knowledge-base.md`  
Update policy: add dated evidence notes; do not silently overwrite earlier observations or imply untested integrations are operational.
