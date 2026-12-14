# Target Execution and Return Flow

This is a conceptual relationship map, not a claim that all links currently work end-to-end.

```text
User / ChatGPT
  -> ChatGPT App
  -> MCP invocation
  -> IRIS API Gateway
  -> Adapter
  -> Packet validation
  -> LoopController / IRIS route authority
  -> Node Registry lookup
  -> Capability Registry contract check
  -> Target dispatch
  -> Selected Runtime Provider OR Remote Device Gateway
  -> Execution result
  -> Evidence persistence
  -> Return route / result correlation
  -> Adapter output mapping
  -> MCP result
  -> App UI / ChatGPT response
```

## Important distinctions

1. Request received is not execution started.
2. Dispatch accepted is not execution completed.
3. Device command sent is not device action confirmed.
4. Runtime process exit is not necessarily task acceptance; validate task-specific output.
5. Evidence must be linked to the execution and source packet using stable identifiers.
6. Return routing is governed by IRIS's configured route behavior; do not replace it with an assumed linear pipeline.

## Target and Adapter relationship

The Adapter is a boundary/control component. The Target follows the route or direct destination supplied by the authoritative IRIS routing layer. This document does not prescribe that every intermediate node must be traversed; route semantics remain owned by IRIS.
