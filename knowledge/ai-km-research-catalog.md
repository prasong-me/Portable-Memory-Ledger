# AI Knowledge Base — Research & Technical Source Catalog

- Catalog ID: AI-KB-CATALOG-001
- Checked: 2026-12-15
- Status: Initial source collection; not exhaustive.
- Companion: [Web Application Architecture](ai-knowledge-web-app-architecture.md)
- Existing related material: [OpenAI / ChatGPT Runtime Knowledge Base](openai-chatgpt-runtime-knowledge-base.md)

## Scope and record policy

This catalog distinguishes:
- RETRIEVAL_RAG: source records stay external; indexes retrieve evidence at inference time.
- MODEL_TRAINING: training or adaptation changes model parameters or trains adapters.
- APPLICATION_ENGINEERING: software architecture and runtime.
- GOVERNANCE_SECURITY: privacy, rights, safety and risk management.

Each source record carries title, author/organization, date, URL, source type, tags, summary, application relevance, prerequisites, learning mode, verification status and version notes. Rolling documentation is marked as such; pin versions/commits before implementation.

## Source records

### AI foundations

#### AI-FOUND-001 — Attention Is All You Need
- Authors: Ashish Vaswani et al. | Date: 2017
- URL: https://arxiv.org/abs/1706.03762
- Type: Foundational research paper (NeurIPS)
- Tags: transformer, attention, sequence-modeling
- Summary: Introduces the Transformer architecture based on attention rather than recurrent or convolutional sequence processing.
- Relevance: Foundation for understanding modern LLMs, context processing and attention.
- Prerequisites: Linear algebra, probability, neural-network fundamentals.
- Learning mode: MODEL_TRAINING | Verification: Paper identified.

#### AI-FOUND-002 — BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding
- Authors: Jacob Devlin et al. | Date: 2018 preprint / 2019 NAACL
- URL: https://arxiv.org/abs/1810.04805
- Type: Research paper
- Tags: language-model-pretraining, masked-language-model, representation-learning
- Summary: Bidirectional Transformer pretraining using masked language modeling followed by task-specific adaptation.
- Relevance: Encoder models, embeddings, classification and domain adaptation.
- Prerequisites: Transformer and language-model basics.
- Learning mode: MODEL_TRAINING | Verification: Paper identified.

#### AI-FOUND-003 — Language Models are Few-Shot Learners
- Authors: Tom B. Brown et al. | Date: 2020
- URL: https://arxiv.org/abs/2005.14165
- Type: Research paper (NeurIPS)
- Tags: autoregressive-LLM, in-context-learning, scaling
- Summary: Studies large autoregressive language models and few-shot behavior from examples supplied in context.
- Relevance: Explains why prompting can alter behavior without changing model weights.
- Prerequisites: Autoregressive language modeling.
- Learning mode: MODEL_TRAINING | Verification: Paper identified.

### OpenAI APIs and platform

#### AI-OPENAI-001 — Responses API overview
- Organization: OpenAI | Date: Rolling docs; checked 2026-12-15
- URL: https://developers.openai.com/api/reference/responses/overview
- Type: Official API reference
- Tags: Responses-API, multimodal, tools, conversation-state
- Summary: Model response interface supporting text/image inputs, stateful interactions, built-in tools and function calling.
- Relevance: Candidate primary model interface for inference and tool use.
- Prerequisites: API credentials, server-side secret management, request/response handling.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official reference found.
- Version note: Recheck model availability, SDK methods and endpoint behavior before implementation.

#### AI-OPENAI-002 — Migrate to the Responses API
- Organization: OpenAI | Date: Rolling docs; checked 2026-12-15
- URL: https://developers.openai.com/api/docs/guides/migrate-to-responses
- Type: Official migration guide
- Tags: Responses-API, Chat-Completions, migration, tools
- Summary: OpenAI recommends Responses for new projects while Chat Completions remains supported; explains migration and tool capabilities.
- Relevance: Avoids coupling new architecture to a legacy interaction pattern.
- Prerequisites: OpenAI API integration.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official guide found.

#### AI-OPENAI-003 — Vector embeddings
- Organization: OpenAI | Date: Rolling docs; checked 2026-12-15
- URL: https://developers.openai.com/api/docs/guides/embeddings
- Type: Official API guide
- Tags: embeddings, semantic-search, multilingual, vector-database
- Summary: Describes embeddings as numeric vectors for semantic search, clustering, recommendations and classification; documents text-embedding-3 models and configurable dimensions.
- Relevance: Candidate embedding service; evaluate Thai/English quality, privacy, price and dimensions.
- Prerequisites: Text preprocessing, vector storage, distance metric.
- Learning mode: RETRIEVAL_RAG | Verification: Official guide found.
- Version note: Store exact model ID/dimensions per index version; model changes require re-embedding or a separate index.

#### AI-OPENAI-004 — Retrieval guide
- Organization: OpenAI | Date: Rolling docs; checked 2026-12-15
- URL: https://developers.openai.com/api/docs/guides/retrieval
- Type: Official API guide
- Tags: retrieval, vector-stores, semantic-search, hybrid-search, ranking
- Summary: Describes vector stores, semantic search, filtering, query rewriting, ranking and hybrid weighting.
- Relevance: Reference for managed retrieval; compare against self-managed PostgreSQL/pgvector for control and portability.
- Prerequisites: Source documents, embedding/indexing configuration.
- Learning mode: RETRIEVAL_RAG | Verification: Official guide found.
- Version note: Recheck hosted limits, pricing, retention and ranking behavior.

#### AI-OPENAI-005 — File search
- Organization: OpenAI | Date: Rolling docs; checked 2026-12-15
- URL: https://developers.openai.com/api/docs/guides/tools-file-search
- Type: Official API guide
- Tags: file-search, Responses-API, vector-store, semantic-search, keyword-search
- Summary: Hosted Responses tool searches uploaded files using semantic and keyword search after files are added to vector stores.
- Relevance: Optional managed retrieval adapter; should not replace canonical source records and provenance.
- Prerequisites: Files API, vector store, upload and access policy.
- Learning mode: RETRIEVAL_RAG | Verification: Official guide found.

#### AI-OPENAI-006 — Model optimization
- Organization: OpenAI | Date: Rolling docs; checked 2026-12-15
- URL: https://developers.openai.com/api/docs/guides/model-optimization
- Type: Official guide
- Tags: evals, prompt-engineering, fine-tuning, optimization
- Summary: Recommends representative examples, a baseline, prompt iteration and held-out evaluation before fine-tuning.
- Relevance: Establish evaluation-before-optimization as a requirement.
- Prerequisites: Versioned examples, quality rubric, evaluation harness.
- Learning mode: MODEL_TRAINING | Verification: Official guide found.
- Availability caveat: At check date, guide stated eligible existing customers could create fine-tuning jobs until 2026-12-15 subject to base-model availability. This does not establish universal account/model eligibility; verify directly before relying on hosted fine-tuning.

#### AI-OPENAI-007 — Using tools
- Organization: OpenAI | Date: Rolling docs; checked 2026-12-15
- URL: https://developers.openai.com/api/docs/guides/tools
- Type: Official API guide
- Tags: function-calling, MCP, web-search, tool-use, agents
- Summary: Describes built-in tools, function calling, programmatic tool calling and remote MCP.
- Relevance: Adapter boundary for external capabilities; authorization must remain server-side.
- Prerequisites: Tool schemas, permission model, audit logging.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official guide found.

### Backend, frontend and data

#### APP-FASTAPI-001 — FastAPI Tutorial
- Organization: FastAPI | Date: Rolling docs; checked 2026-12-15
- URL: https://fastapi.tiangolo.com/tutorial/
- Type: Official framework docs
- Tags: Python, REST, validation, async, dependency-injection
- Summary: Official guide to request handling, validation, dependencies, security and API docs.
- Relevance: Baseline backend implementation reference.
- Prerequisites: Python, typing, HTTP and ASGI.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official docs found.

#### APP-FASTAPI-002 — Bigger Applications: Multiple Files
- Organization: FastAPI | Date: Rolling docs; checked 2026-12-15
- URL: https://fastapi.tiangolo.com/tutorial/bigger-applications/
- Type: Official framework docs
- Tags: routers, modularity, dependency-injection
- Summary: Demonstrates APIRouter-based modular applications and composing routers.
- Relevance: Separate knowledge, ingestion, retrieval, model, user, admin and audit modules.
- Prerequisites: FastAPI basics, Python packages.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official docs found.

#### APP-FASTAPI-003 — FastAPI Security
- Organization: FastAPI | Date: Rolling docs; checked 2026-12-15
- URL: https://fastapi.tiangolo.com/tutorial/security/
- Type: Official framework docs
- Tags: OAuth2, JWT, authentication, password-hashing
- Summary: Framework security patterns and dependencies for authentication.
- Relevance: Starting point; production identity, authorization, tenant isolation and key rotation need explicit design.
- Prerequisites: HTTP security and identity concepts.
- Learning mode: GOVERNANCE_SECURITY | Verification: Official docs found.

#### APP-FASTAPI-004 — Deployment Concepts
- Organization: FastAPI | Date: Rolling docs; checked 2026-12-15
- URL: https://fastapi.tiangolo.com/deployment/concepts/
- Type: Official deployment docs
- Tags: deployment, HTTPS, process-management, replication, memory
- Summary: Covers HTTPS termination, startup, restart, replication, workers and memory.
- Relevance: Production deployment checklist.
- Prerequisites: Linux/container and networking basics.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official docs found.

#### APP-DB-001 — PostgreSQL Full Text Search Indexes
- Organization: PostgreSQL Global Development Group | Version: PostgreSQL 19 docs; checked 2026-12-15
- URL: https://www.postgresql.org/docs/current/textsearch-indexes.html
- Type: Official database docs
- Tags: PostgreSQL, full-text-search, GIN, GiST
- Summary: Describes GIN and GiST indexes for text search; GIN is preferred for many full-text workloads.
- Relevance: Lexical retrieval alongside vector search.
- Prerequisites: tsvector/tsquery and text-search configuration.
- Learning mode: RETRIEVAL_RAG | Version note: Pin PostgreSQL major version.

#### APP-DB-002 — pgvector
- Organization: pgvector project | Date: Rolling README; checked 2026-12-15
- URL: https://github.com/pgvector/pgvector
- Type: Open-source extension documentation
- Tags: PostgreSQL, vector-search, HNSW, IVFFlat, hybrid-search
- Summary: Adds exact and approximate vector search, HNSW/IVFFlat, distance operators and combination with PostgreSQL full-text search.
- Relevance: Candidate initial vector layer alongside canonical relational records; benchmark recall, latency and index size.
- Prerequisites: Supported PostgreSQL version, extension, embedding model and dimensions.
- Learning mode: RETRIEVAL_RAG | Version note: Pin extension release and PostgreSQL compatibility.

#### APP-FRONT-001 — React Learn
- Organization: React team | Date: Rolling docs; checked 2026-12-15
- URL: https://react.dev/learn
- Type: Official frontend docs
- Tags: frontend, components, state, UI
- Summary: Component-based UI, state, events, rendering and composition.
- Relevance: Candidate frontend for library, source review, ingestion, dataset and evaluation screens.
- Prerequisites: JavaScript/TypeScript, HTML, CSS.
- Learning mode: APPLICATION_ENGINEERING

#### APP-FRONT-002 — TypeScript Handbook
- Organization: Microsoft TypeScript team | Date: Rolling docs; checked 2026-12-15
- URL: https://www.typescriptlang.org/docs/handbook/intro.html
- Type: Official language docs
- Tags: TypeScript, types, frontend, API-contracts
- Summary: Type system and language features for typed JavaScript.
- Relevance: Safer API contracts and UI data handling.
- Prerequisites: JavaScript basics.
- Learning mode: APPLICATION_ENGINEERING

### Retrieval, ingestion and knowledge graphs

#### AI-RAG-001 — Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
- Authors: Patrick Lewis et al. | Date: 2020
- URL: https://arxiv.org/abs/2005.11401
- Type: Foundational research paper (NeurIPS)
- Tags: RAG, retrieval, dense-index, knowledge-intensive-NLP
- Summary: Combines a parametric seq2seq model with a non-parametric dense index accessed by a neural retriever.
- Relevance: Foundational model for grounding responses in externally managed knowledge.
- Prerequisites: Dense retrieval, embeddings, language models.
- Learning mode: RETRIEVAL_RAG | Verification: Paper identified.

#### AI-RAG-002 — GraphRAG
- Organization: Microsoft Research / open-source project | Date: Rolling docs; checked 2026-12-15
- URL: https://github.com/microsoft/graphrag
- Type: Research implementation and project docs
- Tags: GraphRAG, knowledge-graph, entity-extraction, global-search
- Summary: Extracts entities/relationships and uses graph structure and community summaries for question answering.
- Relevance: Advanced retrieval option for cross-document questions; compare complexity and cost against baseline RAG.
- Prerequisites: Parsing, entity extraction, graph storage, evaluation.
- Learning mode: RETRIEVAL_RAG | Version note: Pin release/commit.

#### AI-RAG-003 — ARES: An Automated Evaluation Framework for RAG Systems
- Authors: Jon Saad-Falcon et al. | Date: 2023
- URL: https://arxiv.org/abs/2311.09476
- Type: Research paper
- Tags: RAG-evaluation, context-relevance, faithfulness, answer-relevance
- Summary: Proposes automated RAG evaluation using lightweight judges and prediction-powered inference.
- Relevance: Test harness for context quality and grounded answers.
- Prerequisites: Evaluation questions, evidence passages, labels or judge configuration.
- Learning mode: RETRIEVAL_RAG | Verification: Paper identified.

#### AI-RAG-004 — Ragas Metrics
- Organization: Ragas project | Date: Rolling docs; checked 2026-12-15
- URL: https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/
- Type: Official project docs
- Tags: RAG-evaluation, faithfulness, context-precision, context-recall
- Summary: Metrics include context precision/recall, faithfulness and response relevance.
- Relevance: Candidate metric library; validate automated metrics against human judgments.
- Prerequisites: Evaluation questions, references and judge configuration.
- Learning mode: RETRIEVAL_RAG | Version note: Pin library version.

### Model training and adaptation

#### AI-TRAIN-001 — LoRA: Low-Rank Adaptation of Large Language Models
- Authors: Edward J. Hu et al. | Date: 2021
- URL: https://arxiv.org/abs/2106.09685
- Type: Research paper
- Tags: fine-tuning, PEFT, LoRA, adapters
- Summary: Freezes pretrained weights and adds trainable low-rank matrices to reduce trainable parameter and optimizer memory.
- Relevance: Candidate adaptation of open-weight models for task behavior and format.
- Prerequisites: Compatible model, licensed data, GPU, Transformers/PEFT.
- Learning mode: MODEL_TRAINING | Verification: Paper identified.

#### AI-TRAIN-002 — QLoRA: Efficient Finetuning of Quantized LLMs
- Authors: Tim Dettmers et al. | Date: 2023
- URL: https://arxiv.org/abs/2305.14314
- Type: Research paper
- Tags: QLoRA, quantization, PEFT, memory-efficient-training
- Summary: Combines a frozen 4-bit quantized base model with trainable LoRA adapters.
- Relevance: Candidate for constrained-resource adaptation; actual hardware needs depend on model and sequence/batch settings.
- Prerequisites: Quantization-compatible model, PEFT, supported backend, GPU.
- Learning mode: MODEL_TRAINING | Verification: Paper identified.

#### AI-TRAIN-003 — Direct Preference Optimization
- Authors: Rafael Rafailov et al. | Date: 2023
- URL: https://arxiv.org/abs/2305.18290
- Type: Research paper
- Tags: preference-optimization, DPO, alignment
- Summary: Direct preference objective that avoids a separately trained reward model in the original RLHF formulation.
- Relevance: Advanced optional training after high-quality preference data and supervised baseline.
- Prerequisites: Base model, preferred/rejected pairs, training/evaluation infrastructure.
- Learning mode: MODEL_TRAINING | Verification: Paper identified.

#### AI-TRAIN-004 — Don't Stop Pretraining: Adapt Language Models to Domains and Tasks
- Authors: Venkata Pranav Shankar et al. (verify full author metadata against ACL record) | Date: 2020
- URL: https://aclanthology.org/2020.acl-main.740/
- Type: Peer-reviewed ACL paper
- Tags: domain-adaptation, continued-pretraining, task-adaptive-pretraining
- Summary: Studies continued pretraining on domain- and task-relevant corpora before task fine-tuning.
- Relevance: Distinguishes domain learning through parameter updates from query-time retrieval.
- Prerequisites: Licensed corpus, compatible base/tokenizer, compute, held-out tests.
- Learning mode: MODEL_TRAINING | Verification: ACL record found; author metadata requires bibliography normalization.

#### AI-TRAIN-005 — Transformers PEFT documentation
- Organization: Hugging Face | Date: Versioned/rolling docs; checked 2026-12-15
- URL: https://huggingface.co/docs/transformers/en/peft
- Type: Official library documentation
- Tags: Transformers, PEFT, LoRA, adapters
- Summary: Adapter training in Transformers; base weights remain frozen and adapter checkpoints can be saved separately.
- Relevance: Implementation reference for reproducible open-model adaptation.
- Prerequisites: Python, PyTorch, Transformers, PEFT, compatible model.
- Learning mode: MODEL_TRAINING | Version note: Pin library versions.

#### AI-TRAIN-006 — TRL PEFT Integration
- Organization: Hugging Face | Date: Rolling docs; checked 2026-12-15
- URL: https://huggingface.co/docs/trl/main/peft_integration
- Type: Official library docs
- Tags: TRL, SFT, DPO, GRPO, PEFT, QLoRA
- Summary: Integrates PEFT with TRL trainers and documents LoRA/QLoRA dependencies.
- Relevance: Practical SFT and preference-training experimentation.
- Prerequisites: PyTorch, Transformers, TRL, PEFT; bitsandbytes where required.
- Learning mode: MODEL_TRAINING | Version note: main may require unreleased code; pin stable versions.

#### AI-TRAIN-007 — Fine-tune a quantized model
- Organization: Hugging Face Transformers | Date: Rolling docs; checked 2026-12-15
- URL: https://huggingface.co/docs/transformers/main/quantization/finetune
- Type: Official library docs
- Tags: quantization, QLoRA, LoRA, fine-tuning
- Summary: Quantized weights generally remain frozen while adapters are trained on top.
- Relevance: Practical details for memory-constrained training.
- Prerequisites: Compatible quantization backend, PEFT adapter and training stack.
- Learning mode: MODEL_TRAINING | Version note: Pin library and hardware compatibility.

### Evaluation, security, governance and operations

#### AI-EVAL-001 — Model optimization and evaluation best practices
- Organization: OpenAI | Date: Rolling docs; checked 2026-12-15
- URL: https://developers.openai.com/api/docs/guides/model-optimization
- Type: Official guidance
- Tags: evaluation, held-out-data, prompt-optimization
- Summary: Establish representative baselines and compare changes on held-out examples.
- Relevance: Every retrieval or training change needs stable regression tests.
- Prerequisites: Versioned datasets, task rubric, evaluation runner.
- Learning mode: APPLICATION_ENGINEERING

#### AI-GOV-001 — NIST AI RMF Generative AI Profile (NIST AI 600-1)
- Authors: Chloe Autio et al.; NIST | Date: 2024-07-26
- URL: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
- Type: Government risk-management publication
- Tags: governance, risk-management, generative-AI, lifecycle
- Summary: Companion to NIST AI RMF 1.0 for risks and actions across generative AI design, development, use and evaluation.
- Relevance: Governance framework for data, models, deployment, monitoring and incident response.
- Prerequisites: System context, roles, risk owners and lifecycle process.
- Learning mode: GOVERNANCE_SECURITY | Verification: NIST publication record found.

#### AI-SEC-001 — OWASP Top 10 for Large Language Model Applications
- Organization: OWASP GenAI Security Project | Date: Edition must be pinned; checked 2026-12-15
- URL: https://owasp.org/projects/top-10-for-large-language-model-applications
- Type: Community security guidance
- Tags: prompt-injection, data-poisoning, insecure-output, supply-chain, privacy, excessive-agency
- Summary: Covers risks including prompt injection, insecure output, training-data poisoning, denial of service, supply chain, sensitive data disclosure and excessive agency.
- Relevance: Threat-model checklist for ingestion, retrieval, tools and training.
- Prerequisites: Application threat model and data-flow diagrams.
- Learning mode: GOVERNANCE_SECURITY | Version note: Record edition/year; do not mix editions.

#### AI-SEC-002 — Prompt Injection
- Organization: OWASP GenAI Security Project | Date: Rolling glossary; checked 2026-12-15
- URL: https://genai.owasp.org/glossary/prompt-injection/
- Type: Security glossary
- Tags: direct-injection, indirect-injection, untrusted-content
- Summary: Malicious instructions in inputs attempt to override intended model behavior; includes direct and indirect attacks.
- Relevance: Retrieved documents are untrusted data, not privileged instructions; enforce least privilege and server-side tool authorization.
- Prerequisites: Prompt/data boundary, tool permissions and security tests.
- Learning mode: GOVERNANCE_SECURITY

#### AI-OPS-001 — OpenTelemetry Concepts
- Organization: OpenTelemetry / CNCF | Date: Rolling docs; checked 2026-12-15
- URL: https://opentelemetry.io/docs/concepts/
- Type: Official observability docs
- Tags: observability, traces, metrics, logs, context-propagation
- Summary: Defines telemetry concepts including traces, metrics, logs and context propagation.
- Relevance: Trace requests across API, workers, retrieval, model calls and storage while minimizing sensitive logging.
- Prerequisites: Instrumentation, collector/exporter, retention/privacy policy.
- Learning mode: APPLICATION_ENGINEERING

#### AI-OPS-002 — MLflow Tracking
- Organization: MLflow | Date: Rolling docs; checked 2026-12-15
- URL: https://mlflow.org/docs/latest/ml/tracking
- Type: Official project docs
- Tags: experiment-tracking, model-registry, metrics, artifacts
- Summary: Tracks experiment parameters, metrics and artifacts; model registry can use a database-backed store.
- Relevance: Candidate experiment and model-lineage service for self-managed training.
- Prerequisites: Tracking server, artifact store, database backend, access control.
- Learning mode: MODEL_TRAINING | Version note: Pin MLflow version.

## Architecture conclusions (inference, not implementation facts)

1. Keep canonical source records independent of any model provider.
2. Build ingestion and RAG first for immediate, auditable knowledge access.
3. Treat embeddings and indexes as rebuildable derived artifacts.
4. Keep training datasets, checkpoints, adapters and evaluation separate from RAG indexes.
5. Use RAG for changing facts; use training for measured task behavior/domain adaptation.
6. Evaluate retrieval quality separately from generation faithfulness and model task performance.
7. Treat ingested and retrieved content as untrusted; enforce permissions outside the model.
8. Use provider adapters so hosted and self-hosted models can change without changing the knowledge domain model.

## Research gaps

- Current OpenAI model catalog, data retention, privacy, rate limits, pricing, audio/image/video, batch and per-account fine-tuning eligibility.
- Pretraining lifecycle, tokenizer training, distributed training, checkpointing, RLHF variants, distillation, catastrophic forgetting and model licenses.
- Dataset copyright/licensing, consent, provenance, PII, retention and jurisdictional compliance.
- OCR/PDF/HTML/table extraction benchmarks and Thai-English extraction quality.
- Vector DB comparisons; RDF, OWL, SPARQL, SHACL and ontology standards.
- Frontend accessibility, internationalization, browser security and UI testing.
- Queues, retries, idempotency, backup/restore, disaster recovery, multi-tenancy and CI/CD.
- Thai-language retrieval/generation benchmarks, human evaluation and data contamination.
- Version-pinned primary sources and normalized bibliographic metadata for all papers.

## Change log

### 2026-12-15 — Initial catalog
- Added OpenAI, FastAPI, PostgreSQL, pgvector, React, TypeScript, Hugging Face, NIST, OWASP, OpenTelemetry and MLflow sources.
- Added foundational Transformer, BERT, few-shot LLM, RAG, LoRA, QLoRA, DPO and domain-adaptation research.
- Recorded time-sensitive OpenAI fine-tuning availability caveat for re-verification.
- No model training, application deployment or live API integration was performed.


## ChatGPT Apps, MCP plugins and extensions — official platform sources

#### AI-CHATGPT-001 — Building with the Apps SDK
- Organization: OpenAI | Updated: 2026-12-13 (page reports updated 2 days before 2026-12-15)
- URL: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
- Type: Official Help Center documentation
- Tags: Apps-SDK, ChatGPT-apps, MCP, developer-workflow, submission
- Summary: Describes building app logic and UI with Apps SDK/MCP, connecting an existing backend, testing custom MCP apps in ChatGPT and preparing app submissions.
- Relevance: Defines the builder lifecycle from development through ChatGPT testing and submission.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official page retrieved 2026-12-15.

#### AI-CHATGPT-002 — MCP server and UI quickstart
- Organization: OpenAI | Date: Rolling developer documentation; checked 2026-12-15
- URL: https://developers.openai.com/plugins/build/app-quickstart
- Type: Official developer quickstart
- Tags: MCP-server, MCP-Apps, UI-resource, tool-registration, transport
- Summary: Demonstrates an MCP server with tools and optional UI, MCP Apps host bridge and server endpoint setup.
- Relevance: Primary implementation reference for generated server and widget templates.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official page retrieved 2026-12-15.

#### AI-CHATGPT-003 — Plugin Extensions
- Organization: OpenAI | Date: Rolling developer documentation; checked 2026-12-15
- URL: https://developers.openai.com/plugins/build/extensions
- Type: Official developer documentation
- Tags: MCP-extensions, sidebar, composer, file-viewer, TypeScript-SDK, Python-SDK
- Summary: Describes OpenAI MCP Extensions for integrating plugins with ChatGPT surfaces including sidebar, composer and file viewers.
- Relevance: Defines optional extension-specific capabilities beyond standard MCP tools and MCP Apps UI.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official page retrieved 2026-12-15.

#### AI-CHATGPT-004 — Connecting custom MCP servers in ChatGPT
- Organization: OpenAI | Updated: 2026-12-13 (page reports updated 2 days before 2026-12-15)
- URL: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers
- Type: Official Help Center documentation
- Tags: custom-MCP, ChatGPT-connection, workspace-permissions, authentication, installation
- Summary: Explains availability, workspace permissions, endpoint/authentication setup, tool scanning and publishing controls for custom MCP servers.
- Relevance: Separates generated package, workspace connection and publication states.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official page retrieved 2026-12-15.

#### AI-CHATGPT-005 — Apps in ChatGPT
- Organization: OpenAI | Updated: 2026-12-13 (page reports updated 2 days before 2026-12-15)
- URL: https://help.openai.com/en/articles/11487775-connectors-in-chatgpt
- Type: Official Help Center documentation
- Tags: ChatGPT-apps, custom-apps, Plugins-directory, distribution
- Summary: Describes apps as integrations, custom MCP-backed apps and the distinction between workspace custom-app availability and plugin-directory distribution.
- Relevance: Prevents the builder from treating connection and public listing as the same operation.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official page retrieved 2026-12-15.

#### AI-CHATGPT-006 — Official Apps SDK examples
- Organization: OpenAI | Repository: openai/openai-apps-sdk-examples | Checked: 2026-12-15
- URL: https://github.com/openai/openai-apps-sdk-examples
- Type: Official example repository
- Tags: Apps-SDK, sample-apps, MCP, testing, deployment
- Summary: Provides example implementations and testing guidance for adding apps to ChatGPT, including local server exposure for development.
- Relevance: Use as an upstream template and validation reference rather than inventing generated patterns.
- Learning mode: APPLICATION_ENGINEERING | Verification: Official repository located 2026-12-15.

