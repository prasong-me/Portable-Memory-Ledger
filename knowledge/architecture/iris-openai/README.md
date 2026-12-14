# IRIS × OpenAI Architecture Knowledge Package

**Package version:** 1.0.0  
**Recorded:** 2026-12-15  
**Status:** Architecture specification; implementation status varies by component.

## Contents

- [Machine-readable architecture tree](architecture-tree.json)
- [Hierarchical ID convention](../../contracts/identity/hierarchical-id-convention.md)
- [Human-readable tree](architecture-tree.md)
- [Component boundaries](component-boundaries.md)
- [Execution and return flow](execution-flow.md)
- [Runtime matrix](runtime-matrix.md)

## Scope

This package captures the architecture discussed for ChatGPT Host, Apps SDK, MCP, IRIS Adapter and Packet contracts, API Gateway, iris-core-runtime, language runtimes, LoopController, registries, remote devices, evidence storage, Web Console, and Extension Builder.

The tree is descriptive. It does not claim that Python, Java, backend execution, device execution, OAuth, or end-to-end MCP operations are deployed. Check status labels and evidence before relying on any component.

## Identity and ownership boundaries

- OpenAI owns the ChatGPT host and platform capabilities.
- IRIS owns its external runtime logic, route definitions, node/capability registries, and authoritative execution state.
- The Extension Builder describes and exports configuration; it does not become the IRIS runtime.
- PML preserves portable knowledge, provenance, and audit history; it does not replace IRIS Core Runtime or LoopController.
