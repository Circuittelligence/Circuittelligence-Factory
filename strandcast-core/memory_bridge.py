# memory_bridge.py
import os
import sys
import argparse
import requests
import psycopg
from memori import Memori

# --- CLOUDFLARE SECRETS INTEGRATION ---
SECRETS_API = "https://secrets-agent.gabrielj07-gj.workers.dev"
SECRETS_BEARER = os.getenv("CLOUDFLARE_SECRETS_BEARER", "[SET_IN_ENVIRONMENT]")

def get_secret(name):
    """Fetch secret from Cloudflare Worker"""
    try:
        response = requests.get(
            f"{SECRETS_API}?name={name}",
            headers={"Authorization": f"Bearer {SECRETS_BEARER}"},
            timeout=5
        )
        return response.text.strip() if response.status_code == 200 else None
    except: return None

def get_conn_string():
    """Constructs the Postgres connection string from secrets or env."""
    url = os.getenv("DATABASE_URL")
    if not url:
        user = get_secret("POSTGRES_USER") or "circuit_admin"
        pw = get_secret("POSTGRES_PASSWORD")
        host = os.getenv("DB_HOST", "localhost")
        port = os.getenv("DB_PORT", "5432")
        db = "circuit_db"
        if pw:
            url = f"postgresql://{user}:{pw}@{host}:{port}/{db}"
        else:
            url = f"postgresql://{user}@{host}:{port}/{db}"
    return url

def get_memory_engine():
    # Native psycopg connection with autocommit enabled 
    # (Fixes missing commit() in some SDK internal drivers)
    conn_str = get_conn_string()
    return Memori(conn=lambda: psycopg.connect(conn_str, autocommit=True))

def add_memory(content, entity_id="gabrielj07"):
    try:
        agent = get_memory_engine()
        # 1. Resolve External ID to Internal Integer ID
        internal_id = agent.config.storage.driver.entity.create(entity_id)
        
        # 2. Store the fact (SDK expects a list of facts)
        agent.config.storage.driver.entity_fact.create(internal_id, [content])
        print(f"✅ Memory Secured for '{entity_id}' (ID: {internal_id}): {content[:50]}...")
    except Exception as e:
        print(f"❌ Memory Save Failed: {e}")

def search_memory(query):
    try:
        agent = get_memory_engine()
        # Recall relevant context using structured SQL retrieval
        results = agent.recall(query)
        print("🧠 RECALLED CONTEXT:")
        if not results:
            print(" (No relevant facts found in structured memory)")
        else:
            for i, res in enumerate(results):
                print(f"[{i+1}] {res}")
    except Exception as e:
        print(f"❌ Memory Recall Failed: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Memori Bridge for Antigravity")
    subparsers = parser.add_subparsers(dest="command")

    # Command: remember
    rem_parser = subparsers.add_parser("remember")
    rem_parser.add_argument("content", type=str)
    rem_parser.add_argument("--entity", type=str, default="gabrielj07")

    # Command: recall
    rec_parser = subparsers.add_parser("recall")
    rec_parser.add_argument("query", type=str)

    args = parser.parse_args()

    if args.command == "remember":
        add_memory(args.content, entity_id=args.entity)
    elif args.command == "recall":
        search_memory(args.query)
    else:
        print("Usage: python memory_bridge.py [remember|recall] 'text'")
