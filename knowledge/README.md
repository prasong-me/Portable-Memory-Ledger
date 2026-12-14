# PML Knowledge Base

This directory stores versioned, portable project knowledge. It is a documentation and knowledge layer, not an execution controller or authoritative runtime state store.

## Knowledge tree

```text
knowledge/
├── README.md
├── architecture/
│   └── iris-openai/
│       ├── README.md
│       ├── architecture-tree.json
│       ├── architecture-tree.md
│       ├── component-boundaries.md
│       ├── execution-flow.md
│       └── runtime-matrix.md
├── contracts/
│   ├── README.md
│   ├── adapter/adapter-contract.schema.json
│   ├── identity/hierarchical-id-convention.md
│   └── packet/packet-contract.schema.json
├── governance/
│   └── evidence-and-status.md
└── sources/
    └── provenance.md
```

## Rules

- Preserve source material and provenance; add revisions rather than silently rewriting history.
- Use stable IDs and explicit schema versions.
- Mark facts as observed, specified, proposed, or unverified.
- Do not interpret a documented component as deployed or operational.
- Keep the IRIS runtime authoritative for runtime state; PML stores portable knowledge and audit records.
- Generate hierarchical node IDs through the pre-root ID Generator convention; keep relationship edges separate from the tree.

## Current knowledge packages

- [IRIS × OpenAI architecture](architecture/iris-openai/README.md)
- [Contract catalog and ID convention](contracts/README.md)
- [Evidence and status rules](governance/evidence-and-status.md)
- [Source provenance](sources/provenance.md)
