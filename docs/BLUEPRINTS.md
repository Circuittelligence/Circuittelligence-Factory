# 🗺️ Circuittelligence: The Master Blueprints

This document codifies the "First Circuit" architecture, hardened for Stage One deployment.

## 🛠️ System Architecture (The First Circuit)

```mermaid
graph TD
    subgraph "Circuit One (Local Host)"
        A["IngestQueue<br/>(C:\\Users\\Public\\IngestQueue)"] --> B["Archivist Agent<br/>(Deterministic Python)"]
        B --> C["Vault / Vault Storage<br/>(Permanent Archive)"]
        
        subgraph "Infrastructure (Podman Stack)"
            D[("PostgreSQL<br/>(pgvector/circuit_db)")]
            E[("Redis<br/>(Message Broker)")]
            F["Directus CMS<br/>(Orchestration UI)"]
        end
        
        B -- "Ingests deterministic embeddings (384D)" --> D
        F -- "Read/Write" --> D
    end

    subgraph "Intelligence Layers"
        G["Deep Memory (RAG)<br/>rag_documents table"]
        H["Procedural Memory (SQL Layer)<br/>memori_entity_fact"]
    end

    D --> G
    D --> H

    subgraph "Client Access"
        I["memory_bridge.py<br/>(Procedural Recall)"]
        J["test_memori_rag.py<br/>(Semantic Search)"]
        K["Memori_Explorer.ipynb<br/>(Interactive Notebook)"]
    end

    G --> J
    G --> K
    H --> I
```

## 💎 Architectural Visualization (Nano Bananna Pro)

The following render provides a high-fidelity conceptual view of the Circuittelligence neural backbone, designed for professional-grade systems hardening.

![Circuittelligence Architecture Render](C:/Users/Gabri/.gemini/antigravity/brain/73902d38-5119-4b30-9432-0c680fb50e05/architecture_render_1766222901039.png)

---

## 🔒 Hardening Protocols

1. **Identity & Secrets**: Zero `.env` policy. All credentials fetched at runtime from Cloudflare Vault.
2. **Data Identity**: SHA256 deterministic hashing ensures no document duplication across ingestion cycles.
3. **Persistence**: Postgres volumes mounted to `C:\Users\Public\CircuitData` for survival across container restarts.
4. **Memory Separation**: 
   - **RAG**: Short-term/Technical retrieval.
   - **SQL Layer**: Long-term/Procedural architectural grounding.
