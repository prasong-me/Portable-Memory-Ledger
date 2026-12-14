# Portable-Memory-Ledger

Portable, auditable, cross-provider memory and execution ledger for AI systems.

## IRIS Knowledge Studio application scaffold

This repository now contains the first full-stack application foundation:

- FastAPI + SQLAlchemy 2 backend
- PostgreSQL 16 persistence
- React + TypeScript + Vite frontend
- MCP Extension Generator that packages a Python MCP server starter ZIP
- Knowledge-record API with SHA-256 content fingerprints
- Docker Compose local environment

### Run locally

1. Install Docker Engine and Docker Compose.
2. Copy .env.example to .env and set a strong POSTGRES_PASSWORD.
3. Run: docker compose up --build
4. Open the web UI at http://localhost:8080 and API docs at http://localhost:8000/docs.

### API

- GET /api/v1/health
- POST, GET /api/v1/knowledge
- GET /api/v1/knowledge/{id}
- POST, GET /api/v1/extensions/projects
- GET /api/v1/extensions/projects/{id}
- POST /api/v1/extensions/projects/{id}/generate — downloads an MCP starter ZIP.

### Current implementation boundary

This is a development foundation, not a production-ready service. Generated MCP capabilities are stubs and must be implemented and security-reviewed. Authentication/RBAC, Alembic migration workflow, private object storage, ingestion/OCR, embeddings/vector retrieval, background jobs, CI, and production secrets are follow-on tasks.

No ChatGPT installation, external MCP registration, or production deployment is performed by this source-code commit. The repository contains source and local container configuration only.
