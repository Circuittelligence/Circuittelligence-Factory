# Self-Hosted RAG Deployment Guide

## ✅ Tailscale Network Confirmed

Your Tailscale mesh network is operational:

```
Circuit One (This Machine):  100.123.151.75 (circuitone)
Circuit Two (Database):      100.80.183.75  (desktop-tslqage)
```

## Quick Start Deployment

### Step 1: Deploy Database Schema on Circuit Two

**Option A: Remote Execution via Tailscale**

If you have SSH access to Circuit Two:

```bash
# Copy migration file to Circuit Two
scp migrations/001_create_rag_documents.sql gabrielj07@100.80.183.75:/tmp/

# SSH into Circuit Two and run migration
ssh gabrielj07@100.80.183.75
psql -U postgres -d circuittelligence -f /tmp/001_create_rag_documents.sql
```

**Option B: Direct Database Connection**

```bash
# From Circuit One, connect directly to Circuit Two's PostgreSQL
psql -h 100.80.183.75 -U postgres -d circuittelligence -f migrations/001_create_rag_documents.sql
```

**Expected Output:**
```
CREATE EXTENSION
CREATE EXTENSION
CREATE TABLE
CREATE INDEX
CREATE INDEX
CREATE INDEX
COMMENT
COMMENT
```

**Verify Table Creation:**
```bash
psql -h 100.80.183.75 -U postgres -d circuittelligence -c "\d rag_documents"
```

### Step 2: Install Python Dependencies (Circuit One)

```bash
cd C:\Users\Gabri\Circuittelligence-Core
pip install -r requirements.txt
```

This installs:
- `pgvector` - PostgreSQL vector extension Python client
- All other dependencies already in requirements.txt

### Step 3: Verify .env Configuration

Check your `.env` file has the correct Circuit Two connection details:

```bash
# Database (Circuit Two via Tailscale)
DB_HOST=100.80.183.75
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=<your_password>
DB_NAME=circuittelligence

# API Keys
GEMINI_API_KEY=<your_gemini_key>
OPENAI_API_KEY=<your_openai_key>
VAST_API_KEY=<your_vast_key>
```

**⚠️ Note:** `RAG_STORE_NAME` is NO LONGER NEEDED (removed in self-hosted version)

### Step 4: Populate RAG Store

**Recommended: Start with circuittelligence-docs repository**

```bash
python populate_rag.py --dir C:\Users\Gabri\circuittelligence-docs --chunk-size 512
```

**Expected Output:**
```
📚 Processing files with extensions: ['.md', '.txt', '.py', '.js', '.ts']
⏳ Connecting to Memory at 100.80.183.75...
✅ Memory Link Established.
📂 Found 47 files to process
📄 Processing: C:\Users\Gabri\circuittelligence-docs\README.md
📦 Created 8 chunks from README.md
✅ Inserted 8/8 chunks from README.md
...
============================================================
🎉 RAG Population Complete!
   Files Processed: 47/47
   Total Chunks Inserted: 312
============================================================
```

**Alternative: Populate from other documentation sources**

```bash
# Obsidian vault (if you have one)
python populate_rag.py --dir C:\path\to\ObsidianVault --extensions ".md"

# Code repositories
python populate_rag.py --dir C:\Projects\MyProject --extensions ".py,.js,.ts,.md"

# Multiple sources (run multiple times, data accumulates)
python populate_rag.py --dir C:\Docs\Technical
python populate_rag.py --dir C:\Docs\API
python populate_rag.py --dir C:\Docs\Architecture
```

### Step 5: Test the RAG Pipeline

**Start Cortex:**

```bash
set PYTHONIOENCODING=utf-8
python -u cortex.py
```

**Expected Startup Logs:**
```
🔌 Cortex Booting...
📂 Working Directory: C:\Users\Gabri\Circuittelligence-Core
🔑 Loading Secrets from: C:\Users\Gabri\Circuittelligence-Core\.env
⏳ Connecting to Memory at 100.80.183.75...
✅ Memory Link Established (Remote Postgres).
✅ Google RAG Connected.
✅ Vast.ai Connected.

🚀 CORTEX LIVE on Circuit One.
   Listening for Agent commands...
```

**Test Query (via MCP client):**

```python
# Example test query
result = await sovereign_query("What is the Ollama network configuration?")
```

**Expected Query Logs:**
```
🧠 Processing Query: What is the Ollama network configuration?
🔍 Generating query embedding...
📚 Searching RAG documents...
✅ Self-Hosted RAG Search Complete. Found 5 relevant documents.
```

**Expected Response Format:**
```
**LOCAL CONTEXT:**
<Memori recall results>

**TECHNICAL DOCS:**
Source: C:\Users\Gabri\circuittelligence-docs\circuit-one\ollama-setup.md
Content: Ollama MUST listen on 0.0.0.0:11434 (NOT 127.0.0.1:11434)...
---
Source: C:\Users\Gabri\circuittelligence-docs\README.md
Content: ...
---
<4 more relevant chunks>

**ANSWER:**
<Gemini's synthesized answer based on local context + RAG docs>
```

## Troubleshooting

### Issue: "relation 'rag_documents' does not exist"

**Diagnosis:** Migration not run on Circuit Two

**Solution:**
```bash
psql -h 100.80.183.75 -U postgres -d circuittelligence -f migrations/001_create_rag_documents.sql
```

### Issue: "connection to server at '100.80.183.75', port 5432 failed"

**Diagnosis:** PostgreSQL not listening on Tailscale interface or firewall blocking

**Solution on Circuit Two:**

1. **Check PostgreSQL is listening on all interfaces:**
```bash
# On Circuit Two
sudo nano /etc/postgresql/*/main/postgresql.conf
# Change: listen_addresses = 'localhost'
# To:     listen_addresses = '*'

# Restart PostgreSQL
sudo systemctl restart postgresql
```

2. **Allow Tailscale subnet in pg_hba.conf:**
```bash
# On Circuit Two
sudo nano /etc/postgresql/*/main/pg_hba.conf
# Add line:
host    all    all    100.64.0.0/10    md5

# Restart PostgreSQL
sudo systemctl restart postgresql
```

3. **Check Windows Firewall (if Circuit Two is Windows):**
```powershell
# On Circuit Two (PowerShell as Admin)
New-NetFirewallRule -DisplayName "PostgreSQL Tailscale" -Direction Inbound -LocalPort 5432 -Protocol TCP -Action Allow
```

### Issue: "No RAG documents found. The rag_documents table may be empty."

**Diagnosis:** Table exists but no documents populated

**Solution:**
```bash
python populate_rag.py --dir C:\Users\Gabri\circuittelligence-docs
```

**Verify documents exist:**
```bash
psql -h 100.80.183.75 -U postgres -d circuittelligence -c "SELECT COUNT(*) FROM rag_documents;"
```

### Issue: "operator does not exist: vector <=> unknown"

**Diagnosis:** pgvector extension not installed on Circuit Two

**Solution on Circuit Two:**
```bash
# Install pgvector (Ubuntu/Debian)
sudo apt install postgresql-*-pgvector

# Or from source
git clone https://github.com/pgvector/pgvector.git
cd pgvector
make
sudo make install

# Enable in database
psql -U postgres -d circuittelligence -c "CREATE EXTENSION vector;"
```

### Issue: Memori embedder fails with "encode() not found"

**Diagnosis:** OpenAI API key missing or Memori not initialized properly

**Solution:**
1. Check `.env` has `OPENAI_API_KEY=...`
2. Verify Memori connection succeeded on startup
3. Check OpenAI API quota/billing

## Performance Verification

### Check RAG Store Statistics

```sql
-- Total documents
SELECT COUNT(*) as total_docs FROM rag_documents;

-- Documents by source file
SELECT
    source_file,
    COUNT(*) as chunks,
    COUNT(*) FILTER (WHERE chunk_embedding IS NOT NULL) as with_embeddings
FROM rag_documents
GROUP BY source_file
ORDER BY chunks DESC;

-- Table size
SELECT pg_size_pretty(pg_total_relation_size('rag_documents'));

-- Index size
SELECT
    schemaname,
    tablename,
    indexname,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size
FROM pg_stat_user_indexes
WHERE tablename = 'rag_documents';
```

### Benchmark Query Performance

```sql
-- Time a sample vector search
EXPLAIN ANALYZE
SELECT content, source_file
FROM rag_documents
WHERE chunk_embedding IS NOT NULL
ORDER BY chunk_embedding <=> '[0.1, 0.2, ..., 0.128]'::vector
LIMIT 5;
```

**Expected:** <100ms for <10,000 documents, <500ms for <100,000 documents

## Maintenance Tasks

### Daily: Update RAG Store

```bash
# Add new documents (append mode)
python populate_rag.py --dir C:\Users\Gabri\circuittelligence-docs
```

### Weekly: Rebuild RAG Store

```bash
# Clear and rebuild (useful if source docs changed significantly)
python populate_rag.py --dir C:\Users\Gabri\circuittelligence-docs --clear
```

### Monthly: Optimize Database

```bash
psql -h 100.80.183.75 -U postgres -d circuittelligence -c "VACUUM ANALYZE rag_documents;"
```

## Integration with N8N Workflows

You can automate RAG updates via N8N on Circuit Two:

**Example N8N Workflow (runs daily at 2 AM):**

```yaml
Trigger: Schedule (Cron: 0 2 * * *)
  ↓
Node 1: SSH to Circuit One
  Command: cd C:\Users\Gabri\Circuittelligence-Core && python populate_rag.py --dir C:\Users\Gabri\circuittelligence-docs
  ↓
Node 2: Notify Linear
  Post to project: "RAG store updated - {{$node["SSH to Circuit One"].json.total_chunks}} chunks"
```

## Cost Comparison

### Before (Google File Search API)
- **RAG Storage:** Google Cloud Storage (~$0.026/GB/month)
- **RAG Search:** Google File Search API (~$0.25 per 1000 queries)
- **Synthesis:** Gemini 2.5 Flash (~$0.075 per 1M input tokens)
- **Example:** 10,000 queries/month = ~$2.50/month RAG + $X synthesis

### After (Self-Hosted RAG)
- **RAG Storage:** Circuit Two PostgreSQL (already paid for)
- **RAG Search:** $0 (local computation)
- **Synthesis:** Gemini 2.5 Flash (~$0.075 per 1M input tokens)
- **Example:** 10,000 queries/month = ~$0 RAG + $X synthesis

**Savings:** ~$2.50/month + better privacy and control

## Network Architecture

```
┌─────────────────────────────────────────────────────────┐
│  Circuit One (100.123.151.75)                           │
│                                                         │
│  ┌─────────────────────────────────────────────┐       │
│  │  Cortex MCP Server (cortex.py)              │       │
│  │  ┌─────────────────────────────────────┐    │       │
│  │  │  sovereign_query()                  │    │       │
│  │  │  1. Generate embedding              │    │       │
│  │  │  2. Send to Circuit Two via         │    │       │
│  │  │     Tailscale (100.80.183.75:5432) │    │       │
│  │  │  3. Receive top 5 chunks            │    │       │
│  │  │  4. Synthesize with Gemini          │    │       │
│  │  └─────────────────────────────────────┘    │       │
│  └─────────────────────────────────────────────┘       │
└─────────────────────────────┬───────────────────────────┘
                              │
                    Tailscale Mesh Network
                    (Encrypted WireGuard Tunnel)
                              │
┌─────────────────────────────▼───────────────────────────┐
│  Circuit Two (100.80.183.75)                            │
│                                                         │
│  ┌─────────────────────────────────────────────┐       │
│  │  PostgreSQL Database (Port 5432)            │       │
│  │  ┌─────────────────────────────────────┐    │       │
│  │  │  rag_documents                      │    │       │
│  │  │  - 312+ document chunks             │    │       │
│  │  │  - Vector embeddings (128d)         │    │       │
│  │  │  - pgvector index for fast search  │    │       │
│  │  └─────────────────────────────────────┘    │       │
│  └─────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────┘
```

## Next Steps

1. ✅ **Tailscale Network** - Already configured
2. ⏳ **Deploy Database Schema** - Run migration on Circuit Two
3. ⏳ **Populate RAG Store** - Load circuittelligence-docs
4. ⏳ **Test Queries** - Verify end-to-end functionality
5. ⏳ **Document in Main Repo** - Update circuittelligence-docs with this info

Ready to proceed with Step 2?
