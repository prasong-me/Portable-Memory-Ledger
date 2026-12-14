# IRIS × OpenAI — Architecture Tree

Status labels describe evidence, not importance: `observed`, `specified`, `proposed`, and `unverified`.

```text
IRIS × OpenAI
├── 01 OpenAI Host Layer
│   ├── ChatGPT Host
│   ├── Conversation / Model Interface
│   ├── Built-in Tools / Multimodal Surface
│   └── App Discovery / Host Permissions
├── 02 ChatGPT App / Apps SDK
│   ├── App Identity / Metadata
│   ├── App UI / Widgets
│   ├── Chat-to-App Interaction
│   └── App Backend Integration
├── 03 MCP Integration
│   ├── MCP Server
│   ├── Tools
│   ├── Resources
│   ├── Prompts
│   └── Authentication / Transport
├── 04 Adapter Layer
│   ├── Identity / Version
│   ├── Input / Output Contracts
│   ├── Route / Runtime Binding
│   └── Error Mapping / Compatibility
├── 05 Packet Layer
│   ├── Identity / Type / Version
│   ├── Header / Metadata
│   ├── Payload
│   └── Validation / Evidence Reference
├── 06 IRIS API Gateway
│   ├── Routes / Authentication
│   ├── Request / Response Contracts
│   └── Runtime Dispatch
├── 07 iris-core-runtime
│   ├── Runtime Entry / Lifecycle
│   ├── Execution Manager / Registry
│   └── Job Handling / Result Return
├── 08 Language and Backend Runtime Providers
│   ├── Python Runtime
│   ├── Java Runtime
│   ├── Backend Server Runtime
│   └── Runtime Manager / Selection
├── 09 LoopController
│   ├── Loop State / Route Selection
│   ├── Target Dispatch
│   └── Return Route / Cycle Control
├── 10 Node Registry
│   ├── Node Identity / Route
│   └── Capability Binding / Availability
├── 11 Capability Registry
│   ├── Capability Identity
│   ├── Input / Output Schema
│   └── Permission / Execution Binding
├── 12 Remote Device Gateway
│   ├── Device Identity / Agent
│   ├── HTTPS / WebSocket / MQTT
│   └── Webhook / Secure Tunnel / Evidence
├── 13 Evidence and Storage
│   ├── Evidence Records / Execution Logs
│   ├── Version / Provenance
│   └── Audit Trail / Supabase Integration
├── 14 IRIS Web Console
│   ├── Architecture / Command Console
│   ├── Node / Capability Inspector
│   ├── Adapter / Packet / Runtime Inspector
│   └── Evidence Viewer / Responsive UI
└── 15 Extension Builder
    ├── Architecture Source / Tree UI
    ├── App / MCP Configuration
    ├── Contract Builder / Runtime Registry
    └── Validation / Export
```

The complete node IDs, ownership, status labels, child nodes, and relationship edges are in [architecture-tree.json](architecture-tree.json). This Markdown view is a readable projection; JSON is the structured source for this package.
