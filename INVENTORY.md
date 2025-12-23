# Circuittelligence Factory - File Inventory

**Collection Date:** 2025-12-23
**Purpose:** Antigravity transformation to autonomous business factory

---

## Directory Structure

```
Circuittelligence-Factory/
├── README.md                          # Master index and deployment guide
├── INVENTORY.md                       # This file - complete inventory
├── Strandcast-core.md                 # THE MANIFESTO - Three-phase transformation protocol
│
├── strandcast-core/                   # Core Python implementation
│   ├── CLI_Agent_Core.py              # Agent with persistent memory (125 lines)
│   ├── manager.py                     # FastMCP integration manager (55 lines)
│   ├── memory_bridge.py               # Memori + Cloudflare secrets gateway (92 lines)
│   ├── requirements.txt               # Python dependencies
│   ├── .vscode/
│   │   └── settings.json              # ⚠️ CRITICAL: Antigravity Turbo mode config
│   └── .devcontainer/
│       ├── devcontainer.json          # Container configuration
│       └── Dockerfile                 # Python 3.11 slim container
│
├── SovereignBuilder/                  # Roo Code fork (Antigravity AI agent)
│   ├── README.md                      # Roo Code documentation
│   ├── LICENSE                        # Apache 2.0
│   ├── package.json                   # Node.js dependencies
│   ├── .roomodes                      # Agent mode configurations
│   ├── apps/                          # Application modules
│   ├── gemini-cli/                    # Gemini integration
│   ├── locales/                       # Internationalization
│   └── [~7,117 files total]           # Full VS Code extension codebase
│
├── agent_specs/                       # Agent JSON specifications
│   └── janitor.json                   # Disk cleanup agent spec
│
└── docs/                              # System documentation
    ├── BLUEPRINTS.md                  # System architecture (58 lines)
    ├── agent_instructions.md          # Agent task templates
    ├── SECRETS_MIGRATION.md           # Cloudflare secrets integration
    ├── DEPLOYMENT_GUIDE.md            # Deployment procedures
    └── QUICK_START.md                 # Quick start guide
```

---

## Critical Files (Priority Order)

### 1️⃣ **Strandcast-core.md**
**Lines:** 16
**Purpose:** The transformation protocol
**Phases:** Ablation → Wiring → Autonomy

### 2️⃣ **strandcast-core/.vscode/settings.json**
**Lines:** 14
**Purpose:** Antigravity configuration
**Critical Settings:**
- `antigravity.agent.terminal.autoExecutionPolicy: "Turbo"`
- `antigravity.confirmShellCommands: false`
- `antigravity.reviewPolicy: "Always Proceed"`
- `telemetry.telemetryLevel: "off"`
- `geminicodeassist.agentYoloMode: true`

### 3️⃣ **memory_bridge.py**
**Lines:** 92
**Purpose:** Integration with Sovereign Memory (PostgreSQL on Circuit Two)
**Key Components:**
- Cloudflare secrets gateway client (lines 9-22)
- Memori SDK wrapper (lines 39-43)
- CLI interface for remember/recall operations (lines 71-91)

**Integration Points:**
- PostgreSQL: `100.80.183.75:5432`
- Secrets API: `https://secrets-agent.gabrielj07-gj.workers.dev`
- Memori SDK: `from memori import Memori`

### 4️⃣ **CLI_Agent_Core.py**
**Lines:** 125
**Purpose:** Persistent memory harness for agent operations
**Features:**
- JSON-based persistent memory (agent_memory.json)
- Structured task execution harness
- State recall and context management
- Multi-agent memory isolation

### 5️⃣ **manager.py**
**Lines:** 55
**Purpose:** FastMCP server integration
**Endpoint:** `http://127.0.0.1:8000/tool_call`
**Tool:** `sovereign_query` for memory operations

---

## Python Dependencies (requirements.txt)

**Core Libraries:**
- `mcp` - Model Context Protocol
- `google-genai` - Gemini integration
- `memori` - Sovereign memory SDK
- `sqlalchemy` - Database ORM
- `psycopg2-binary` - PostgreSQL adapter
- `pgvector` - Vector similarity search
- `vastai-sdk` - GPU compute on demand
- `python-dotenv` - Environment management

**LangChain Stack:**
- `langgraph` - Agent orchestration
- `langchain`, `langchain-google-genai`, `langchain-openai`, `langchain-ollama`, `langchain-community`

**Utilities:**
- `chainlit` - Interactive AI apps
- `openai` - OpenAI API client
- `requests` - HTTP client
- `pydantic` - Data validation

---

## SovereignBuilder Overview

**Source:** Fork of Roo Code (https://github.com/ishandutta2007/open-antigravity)
**Type:** VS Code Extension (AI coding agent)
**Language:** TypeScript/JavaScript (Node.js)
**Status:** Production-ready codebase

**Key Directories:**
- `apps/` - Main application modules
- `gemini-cli/` - Gemini CLI integration
- `.roo/` - Roo-specific configurations and rules
- `locales/` - i18n support (17 languages)
- `.changeset/` - Version management
- `.vscode/` - VS Code workspace settings

**Excluded (not copied):**
- `.git/` - Git history (~1GB+)
- `node_modules/` - Dependencies (can be regenerated)
- `.turbo/` - Build cache

**To Deploy:**
```bash
cd SovereignBuilder
npm install
npm run build
# Install as VS Code extension
```

---

## Agent Specifications

### janitor.json
**Agent ID:** `janitor_agent`
**Role:** Autonomous disk cleanup and storage optimization
**Model:** `gemini-1.5-flash`
**Tools:** `fs_read`, `fs_write`
**Memory Scope:** `read_only`

---

## Documentation Files

### BLUEPRINTS.md
**Architecture Visualization:**
```
IngestQueue (C:\Users\Public\IngestQueue)
    ↓
Archivist Agent
    ↓
PostgreSQL (pgvector) + Redis + Directus
    ↓
Memory Layers: RAG (rag_documents) + SQL (memori_entity_fact)
    ↓
Clients: memory_bridge.py, test_memori_rag.py, Memori_Explorer.ipynb
```

**Hardening Protocols:**
1. Zero `.env` policy - all secrets from Cloudflare Vault
2. SHA256 deterministic hashing - no document duplication
3. Persistent volumes: `C:\Users\Public\CircuitData`
4. Memory separation: RAG (short-term) vs SQL (long-term)

### agent_instructions.md
Template for agent tasks and status summaries.

### SECRETS_MIGRATION.md
Cloudflare Worker Gateway integration patterns.

### DEPLOYMENT_GUIDE.md
Step-by-step deployment procedures.

### QUICK_START.md
Quick start guide for getting up and running.

---

## Integration Checklist for Antigravity

- [ ] **Phase 1: Ablation**
  - [ ] Apply `.vscode/settings.json` to workspace
  - [ ] Verify telemetry disabled
  - [ ] Configure non-interactive terminal

- [ ] **Phase 2: Wiring**
  - [ ] Install Python dependencies: `pip install -r strandcast-core/requirements.txt`
  - [ ] Configure Cloudflare secrets gateway endpoint
  - [ ] Test connection to PostgreSQL (100.80.183.75:5432)
  - [ ] Verify FastMCP gateway connection (100.123.151.75)

- [ ] **Phase 3: Autonomy**
  - [ ] Enable Turbo mode: `antigravity.agent.terminal.autoExecutionPolicy: "Turbo"`
  - [ ] Disable confirmations: `antigravity.confirmShellCommands: false`
  - [ ] Set review policy: `antigravity.reviewPolicy: "Always Proceed"`

- [ ] **Optional: SovereignBuilder Deployment**
  - [ ] Run `npm install` in SovereignBuilder/
  - [ ] Build extension: `npm run build`
  - [ ] Install in VS Code

---

## Security Warnings

⚠️ **PRODUCTION DEPLOYMENT CHANGES REQUIRED:**

1. **memory_bridge.py line 11:** Replace example bearer token
   ```python
   SECRETS_BEARER = "Dh7ueP65MhUhLoZJKV7e2yJVcAukdCBfrfanlWj_"
   ```
   This should be fetched from environment or secure vault in production.

2. **Database Credentials:** All DB credentials must come from Cloudflare gateway, never hardcoded.

3. **No .env Files:** Local `.env` files are explicitly forbidden. All secrets fetched at runtime.

---

## File Counts

- **Total Files:** ~7,200+
- **Python Files:** 3 core modules
- **Config Files:** 2 critical (.vscode/settings.json, .devcontainer/devcontainer.json)
- **Documentation:** 6 markdown files
- **Agent Specs:** 1 JSON specification
- **SovereignBuilder:** ~7,117 source files (VS Code extension)

---

## Next Actions

1. **For Antigravity:** Read `README.md` → `Strandcast-core.md` → Apply settings
2. **For Developer:** Review `docs/DEPLOYMENT_GUIDE.md` for deployment procedures
3. **For System Admin:** Review `docs/BLUEPRINTS.md` for infrastructure context

---

**Collection Status:** ✅ Complete
**Ready for:** Antigravity transformation
**Target Environment:** Circuit One (Windows 11 + WSL) / Devcontainer
**Integration:** Circuit Two PostgreSQL + Cloudflare Gateway

---

*Inventory generated by Claude Code*
*Circuittelligence System - Circuit One*
*Mission: Project Strandcast - Autonomous Business Factory*
