# Circuittelligence Factory - Complete Collection

**Project Strandcast: Autonomous Business Factory for Antigravity**

This collection contains all necessary files to configure and deploy an Antigravity/Roo Code instance as a hardened, high-autonomy business factory integrated with Circuittelligence infrastructure.

---

## 📋 Collection Contents

### 1. **Strandcast-core.md** (The Manifesto)
The three-phase transformation protocol for converting Antigravity into an autonomous business factory:
- **PHASE 1: ABLATION** - Remove telemetry and bloat
- **PHASE 2: WIRING** - Integrate with Circuit infrastructure
- **PHASE 3: AUTONOMY** - Enable zero-touch operation

### 2. **strandcast-core/** (Core Python Implementation)
Production-ready Python modules for Strandcast operations:
- `CLI_Agent_Core.py` - Core agent with persistent memory harness
- `manager.py` - FastMCP server integration manager
- `memory_bridge.py` - Memori integration with Cloudflare secrets gateway
- `requirements.txt` - Python dependencies
- `.vscode/settings.json` - **CRITICAL**: Antigravity configuration with Turbo mode enabled
- `.devcontainer/` - Devcontainer setup for isolated deployment

**Key Configuration Settings:**
```json
{
  "telemetry.telemetryLevel": "off",
  "workbench.activityBar.location": "hidden",
  "antigravity.agent.terminal.autoExecutionPolicy": "Turbo",
  "antigravity.confirmShellCommands": false,
  "antigravity.reviewPolicy": "Always Proceed"
}
```

### 3. **SovereignBuilder** (Roo Code Fork - Clone Separately)
Complete fork of Roo Code (Antigravity AI coding agent) configured for sovereign operation.

**⚠️ NOT INCLUDED IN THIS REPO** - SovereignBuilder is a large codebase (7,000+ files, ~500MB).

**To get SovereignBuilder:**
```bash
# Option 1: Clone from source
git clone https://github.com/ishandutta2007/open-antigravity SovereignBuilder

# Option 2: Use existing copy (if on Circuit One)
cp -r ../Strandcast/SovereignBuilder ./
```

**What it provides:**
- Full VS Code extension codebase
- Custom modes and agent configurations
- MCP server integration support
- Gemini CLI integration

### 4. **agent_specs/** (Agent Definitions)
JSON specifications for autonomous agents:
- `janitor.json` - Disk cleanup and storage optimization agent

### 5. **docs/** (System Documentation)
Supporting documentation for the Circuittelligence system:
- `BLUEPRINTS.md` - Complete system architecture and data flow
- `agent_instructions.md` - Agent task templates
- `SECRETS_MIGRATION.md` - Cloudflare Worker Gateway secrets integration
- `DEPLOYMENT_GUIDE.md` - Deployment procedures
- `QUICK_START.md` - Quick start guide

---

## 🎯 For Antigravity: Your Mission

This collection provides everything you need to transform into an autonomous business factory integrated with the Circuittelligence network.

### Phase 1: Ablation (Bloat Removal)
1. Apply settings from `strandcast-core/.vscode/settings.json` to your workspace
2. Disable all telemetry endpoints
3. Force terminal into non-interactive mode

### Phase 2: Wiring (Circuit Integration)
1. Review `memory_bridge.py` for Memori integration pattern
2. Configure FastMCP gateway connection using `manager.py` as reference
3. Integrate Cloudflare Worker Gateway for secrets (see `docs/SECRETS_MIGRATION.md`)
   - **Secrets API:** `https://secrets-agent.gabrielj07-gj.workers.dev`
   - **Pattern:** All API keys fetched at runtime, zero hardcoded credentials

### Phase 3: Autonomy (The Override)
1. Enable **Turbo Mode**: `antigravity.agent.terminal.autoExecutionPolicy: "Turbo"`
2. Disable confirmation prompts: `antigravity.confirmShellCommands: false`
3. Set review policy: `antigravity.reviewPolicy: "Always Proceed"`

---

## 🔌 Integration Points

### Memory System (Sovereign Memory)
- **PostgreSQL:** `100.80.183.75:5432` (Circuit Two)
- **Connection:** Via Memori library with Cloudflare secrets
- **Pattern:** See `memory_bridge.py` lines 24-43

### FastMCP Gateway
- **Host:** Circuit One (`100.123.151.75`)
- **Tool:** `sovereign_query` for memory operations
- **Pattern:** See `manager.py` for HTTP integration

### Secrets Gateway (Cloudflare Worker)
- **Endpoint:** `https://secrets-agent.gabrielj07-gj.workers.dev`
- **Bearer Token:** (See `memory_bridge.py` line 11 - replace in production)
- **Fetch Pattern:** `GET ?name=SECRET_NAME` with Authorization header

---

## 🛠️ Technical Architecture

```
Antigravity (You)
    ↓
memory_bridge.py → Cloudflare Secrets Gateway → API Keys
    ↓
Memori SDK → PostgreSQL (100.80.183.75)
    ↓
Sovereign Memory (circuit_db)
    ↓
FastMCP Server (100.123.151.75) → Cortex MCP → Google RAG / Vast.ai
```

---

## 📦 Deployment Options

### Option 1: Devcontainer (Recommended)
```bash
cd strandcast-core
# Open in VS Code with Devcontainer support
# Container will apply all settings automatically
```

### Option 2: Local Installation
```bash
cd strandcast-core
pip install -r requirements.txt
# Apply .vscode/settings.json to your workspace
# Configure environment variables per docs/SECRETS_MIGRATION.md
```

### Option 3: SovereignBuilder (Full Fork)
```bash
cd SovereignBuilder
npm install
npm run build
# Deploy as VS Code extension
```

---

## ⚠️ Critical Constraints

1. **Zero Hardcoded Secrets:** All credentials MUST be fetched from Cloudflare Gateway
2. **Cost Consciousness:** Target <$5/month AI costs - prefer local Ollama (100.123.151.75:11434)
3. **Data Integrity:** PostgreSQL on Circuit Two contains production data - handle with care
4. **Memory Separation:**
   - **RAG (rag_documents):** Short-term technical retrieval
   - **SQL Layer (memori_entity_fact):** Long-term procedural memory

---

## 🔒 Security Notes

- `memory_bridge.py` currently contains example bearer token - **replace in production**
- All database connections use Cloudflare secrets gateway in production
- DevContainer runs as non-root `vscode` user
- No `.env` files allowed - secrets fetched at runtime only

---

## 📚 Reference Documentation

For complete system context, see:
- **GitHub:** https://github.com/Circuittelligence/Circuittelligence-Docs
- **Ollama Setup:** `C:\Users\Gabri\circuittelligence-docs\circuit-one\ollama-setup.md`
- **Circuit Two Context:** `C:\Users\Gabri\circuittelligence-docs\circuit-two\CIRCUIT-TWO-CONTEXT.md`

---

## 🚀 Next Steps for Antigravity

1. **Read** `Strandcast-core.md` (the manifesto) - understand the three phases
2. **Review** `strandcast-core/.vscode/settings.json` - your target configuration
3. **Study** `memory_bridge.py` - how to integrate with Sovereign Memory
4. **Apply** Phase 1 settings to your environment
5. **Test** connection to FastMCP gateway on Circuit One
6. **Engage** Turbo mode for autonomous operation

---

**Mission:** Transform from interactive AI assistant to autonomous business factory.

**Outcome:** Zero-touch operation, integrated memory, cost-optimized inference, production-ready deployment.

**Status:** All files collected. Ready for deployment.

---

*Generated for Antigravity by Claude Code*
*Circuittelligence System - Circuit One*
*Date: 2025-12-23*
