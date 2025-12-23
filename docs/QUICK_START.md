# Quick Start: Self-Hosted RAG

**Goal:** Get the self-hosted RAG pipeline operational in 5 steps.

## Current Status

✅ **Code Ready:** cortex.py modified, populate_rag.py created
✅ **Network Ready:** Tailscale mesh connected (100.123.151.75 ↔ 100.80.183.75)
✅ **Database Accessible:** PostgreSQL 15.15 on Circuit Two reachable
⏳ **Blocker:** pgvector extension not installed on Circuit Two

## 5-Step Deployment

### 1️⃣ Install pgvector on Circuit Two (5 minutes)

**If Circuit Two PostgreSQL is in Docker:**

```bash
# SSH into Circuit Two
ssh gabrielj07@100.80.183.75

# Find PostgreSQL container
docker ps | grep postgres

# Install pgvector in container
docker exec -it <postgres_container_name> sh
apk add --no-cache build-base postgresql-dev git
git clone https://github.com/pgvector/pgvector.git
cd pgvector && make && make install
exit

# Restart container
docker restart <postgres_container_name>
```

**If Circuit Two PostgreSQL is native (Ubuntu/Debian):**

```bash
ssh gabrielj07@100.80.183.75
sudo apt update && sudo apt install -y postgresql-15-pgvector
sudo systemctl restart postgresql
```

**Enable extension in database:**

```bash
psql -U circuit_admin -d circuit_db -c "CREATE EXTENSION vector;"
psql -U circuit_admin -d circuit_db -c "SELECT extname, extversion FROM pg_extension WHERE extname = 'vector';"
```

Expected:
```
 extname | extversion
---------+------------
 vector  | 0.5.1
```

### 2️⃣ Deploy Database Schema (1 minute)

**From Circuit One (this machine):**

```bash
cd c:\Users\Gabri\Circuittelligence-Core

python -c "import psycopg2; conn = psycopg2.connect(host='100.80.183.75', port=5432, database='circuit_db', user='circuit_admin', password='Cq.H5*EN84zJ_Xs'); conn.autocommit = True; cursor = conn.cursor(); cursor.execute(open('migrations/001_create_rag_documents.sql').read()); print('Table created successfully!'); conn.close()"
```

Expected:
```
Table created successfully!
```

### 3️⃣ Install Python Dependencies (30 seconds)

```bash
pip install pgvector
```

Or reinstall all:
```bash
pip install -r requirements.txt
```

### 4️⃣ Populate RAG Store (2 minutes)

```bash
python populate_rag.py --dir c:\Users\Gabri\circuittelligence-docs
```

Expected:
```
============================================================
🎉 RAG Population Complete!
   Files Processed: 47/47
   Total Chunks Inserted: 312
============================================================
```

### 5️⃣ Test the Pipeline (1 minute)

**Start Cortex:**

```bash
set PYTHONIOENCODING=utf-8
python -u cortex.py
```

Expected:
```
✅ Memory Link Established (Remote Postgres).
✅ Google RAG Connected.
✅ Vast.ai Connected.
🚀 CORTEX LIVE on Circuit One.
```

**Test a query** (in your MCP client or test script):

```python
result = await sovereign_query("What is the Ollama network configuration?")
print(result)
```

Expected logs:
```
🧠 Processing Query: What is the Ollama network configuration?
🔍 Generating query embedding...
📚 Searching RAG documents...
✅ Self-Hosted RAG Search Complete. Found 5 relevant documents.
```

## ✅ Done!

Your self-hosted RAG pipeline is now operational:
- **No external RAG dependencies** (Google File Search API removed)
- **Full data sovereignty** (all docs on Circuit Two)
- **Cost savings** (~$2.50/month)
- **Semantic search** via pgvector

## Troubleshooting

**Error: "extension 'vector' is not available"**
→ Go back to Step 1, pgvector not installed

**Error: "relation 'rag_documents' does not exist"**
→ Go back to Step 2, run the migration

**Error: "No RAG documents found"**
→ Go back to Step 4, populate the store

**Query returns no results**
→ Check: `psql -h 100.80.183.75 -U circuit_admin -d circuit_db -c "SELECT COUNT(*) FROM rag_documents;"`

## Files Reference

- **Setup Guide:** [RAG_SETUP.md](RAG_SETUP.md)
- **Deployment Guide:** [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- **pgvector Installation:** [migrations/INSTALL_PGVECTOR.md](migrations/INSTALL_PGVECTOR.md)
- **Current Status:** [STATUS.md](STATUS.md)
