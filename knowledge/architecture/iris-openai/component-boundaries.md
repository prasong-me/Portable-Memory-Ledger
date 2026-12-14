# Component Boundaries and Contracts

## Separation of responsibilities

| Component | Responsibility | Must not be confused with |
|---|---|---|
| ChatGPT Host | User interaction and host-provided capabilities | IRIS runtime state owner |
| Apps SDK App | App identity, UI, and host integration | MCP server or runtime executor |
| MCP Server | Exposes declared tools, resources, and prompts | Core business/runtime logic by default |
| Adapter | Translates between external invocation contracts and IRIS contracts | Packet payload or controller |
| Packet | Versioned data envelope passed between components | Adapter implementation |
| API Gateway | Authenticates, validates, and dispatches requests | LoopController's route authority |
| iris-core-runtime | Executes IRIS runtime behavior and owns runtime lifecycle | Documentation-only architecture tree |
| LoopController | Owns route/cycle behavior as defined by IRIS | AI-generated route proposal |
| Node Registry | Resolves node identity and route metadata | Capability implementation |
| Capability Registry | Declares one capability per node binding | Node identity itself |
| Runtime Provider | Runs code/services in a specified environment | Runtime manager or API gateway |
| Evidence Store | Preserves execution evidence and provenance | Derived summaries or UI status badges |
| Web Console | Inspects and controls authorized surfaces | Backend authority unless explicitly connected |
| PML Knowledge Base | Stores portable design knowledge and history | IRIS live state or execution controller |

## Adapter and Packet are independent versioned objects

An Adapter has its own identity, implementation version, accepted input contract, emitted output contract, route/runtime binding, error mapping, and compatibility declaration.

A Packet has its own identity, type, schema version, header, metadata, payload, validation result, and evidence reference. The packet is data; the adapter is the component that interprets or transforms it according to an agreed contract.

A compatibility declaration must explicitly identify supported packet schema versions and any conversion behavior. Never assume that adapter version N supports packet version N merely because the version numbers match.

## Node / Capability invariant

Preserve the rule **1 Node = 1 Capability**. A node may be referenced by more than one route or caller, but that does not justify merging separate node responsibilities into one capability.

## Runtime separation

Python execution, Java execution, and backend server hosting are separate runtime provider classes. A runtime registry should identify provider type, supported version, execution interface, isolation boundary, dependencies, and verification evidence. Do not claim availability from a configuration record alone.


## Hierarchical identity convention

A deterministic ID Generator is positioned before the root tree. It creates IDs from tree depth and sibling order; it does not create a separate node or data layer.

| Tree position | ID shape | Example |
|---|---|---|
| Root | One uppercase letter | `A`, `B`, `C` |
| Second level | Two uppercase letters | `AA`, `AB`, `BA` |
| Third level | Three uppercase letters | `AAA`, `AAB`, `BAA` |
| Alphabet exhausted within a sibling group | Append numeric overflow suffix | `A1`, `AA1`, `AAA1` |

The alphabetic sequence is used first. A numeric suffix is added only after the 26 available alphabetic suffixes for that sibling group are exhausted. IDs are unique and stable. Relationship edges refer to existing IDs and never change the identity of a node.
