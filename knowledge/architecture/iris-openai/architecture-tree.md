# IRIS × OpenAI — Architecture Tree

Status labels describe evidence, not importance: `observed`, `specified`, `proposed`, and `unverified`.

## Pre-root identity control

**Hierarchical Alphabetic ID Generator** runs before a node is registered. It is a control function, not a root, house, node, or additional data layer.

- Root: one uppercase letter (`A`–`Z`).
- Second level: two uppercase letters, inheriting the parent prefix (`AA`, `AB`; under `B`: `BA`, `BB`).
- Third level: three uppercase letters (`AAA`, `AAB`).
- Use the next alphabetic suffix within each sibling group.
- Only after all 26 alphabetic suffixes in that sibling group are used, append a numeric overflow suffix (`A1`, `AA1`, `AAA1`).
- IDs are unique and stable. Relationships reference IDs but do not generate them.

## Tree

```text
IRIS × OpenAI
├── A OpenAI Host Layer
│   ├── AA ChatGPT Host
│   ├── AB Conversation and Model Interface
│   ├── AC Built-in Tools and Multimodal Surface
│   ├── AD App Discovery and Invocation
│   └── AE Host Authentication and Permissions
├── B ChatGPT App / Apps SDK Layer
│   ├── BA App Identity and Metadata
│   ├── BB App UI and Widgets
│   ├── BC Chat-to-App Interaction
│   ├── BD App Backend Integration
│   └── BE App Lifecycle and Platform Configuration
├── C MCP Integration Layer
│   ├── CA MCP Server
│   ├── CB Tools
│   ├── CC Resources
│   ├── CD Prompts
│   ├── CE Authentication and Scopes
│   └── CF Transport and Protocol Lifecycle
├── D Adapter Layer
│   ├── DA Adapter Identity and Version
│   ├── DB Input Contract
│   ├── DC Output Contract
│   ├── DD Route and Runtime Binding
│   ├── DE Error and Status Mapping
│   └── DF Compatibility Declaration
├── E Packet Layer
│   ├── EA Packet Identity and Type
│   ├── EB Packet Version and Schema
│   ├── EC Header and Metadata
│   ├── ED Payload
│   ├── EE Validation Rules
│   └── EF Evidence Reference and Delivery State
├── F IRIS API Gateway
│   ├── FA API Routes
│   ├── FB Authentication and Authorization
│   ├── FC Request Validation
│   ├── FD Response Contract
│   └── FE Runtime Dispatch
├── G iris-core-runtime
│   ├── GA Runtime Entry and Lifecycle
│   ├── GB Execution Manager
│   ├── GC Runtime Registry
│   ├── GD Process and Job Handling
│   └── GE Result Collection and Return
├── H Language and Backend Runtime Providers
│   ├── HA Python Runtime
│   │   ├── HAA Interpreter and Version
│   │   ├── HAB Dependency Environment
│   │   └── HAC Script Executor and Isolation
│   ├── HB Java Runtime
│   │   ├── HBA JDK / JRE and JVM Version
│   │   ├── HBB Compiler and Build Tool
│   │   └── HBC Dependency Environment and Isolation
│   ├── HC Backend Server Runtime
│   │   ├── HCA HTTP Server and API Handlers
│   │   ├── HCB Authentication and Data Access
│   │   ├── HCC Background Jobs and Realtime
│   │   └── HCD Deployment Environment
│   └── HD Runtime Manager and Selection
├── I LoopController
│   ├── IA Loop State
│   ├── IB Route Selection
│   ├── IC Target Dispatch
│   ├── ID Return Route
│   └── IE Cycle Control
├── J Node Registry
│   ├── JA Node Identity
│   ├── JB Node Route / Address
│   ├── JC Node Capability Binding
│   └── JD Node Version and Availability
├── K Capability Registry
│   ├── KA Capability Identity
│   ├── KB Input / Output Schema
│   ├── KC Permission Requirements
│   └── KD Execution Binding
├── L Remote Device Gateway
│   ├── LA Device Identity and Registration
│   ├── LB Device-side Agent
│   ├── LC HTTPS / WebSocket / MQTT
│   ├── LD Webhook and Secure Tunnel
│   └── LE Device Execution Evidence
├── M Evidence and Storage Layer
│   ├── MA Evidence Records
│   ├── MB Execution Logs
│   ├── MC Version and Provenance Records
│   ├── MD Audit Trail
│   └── ME Supabase Integration
├── N IRIS Web Console
│   ├── NA Architecture Tree and Navigation
│   ├── NB Command Console
│   ├── NC Node and Capability Inspector
│   ├── ND Adapter and Packet Inspector
│   ├── NE Runtime Inspector
│   ├── NF Evidence Viewer
│   └── NG Responsive Presentation
├── O Extension Builder
│   ├── OA Architecture JSON Source
│   ├── OB Tree View and Search UI
│   ├── OC App / MCP Metadata Editor
│   ├── OD JSON Export
│   ├── OE Adapter / Packet Contract Builder
│   └── OF Runtime Registry Editor
```

The complete node IDs, ownership, status labels, child nodes, and relationship edges are in [architecture-tree.json](architecture-tree.json). This Markdown view is a readable projection; JSON is the structured source for this package.
