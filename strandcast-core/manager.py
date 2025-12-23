import requests
import json
import os

# Configuration for the FastMCP server
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://127.0.0.1:8000")
INSTRUCTIONS_FILE = "agent_instructions.md"

def read_instructions(file_path: str) -> str:
    """Reads the content of the markdown instructions file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: Instructions file not found at {file_path}")
        return ""
    except Exception as e:
        print(f"Error reading instructions file: {e}")
        return ""

def send_query_to_agent(query: str) -> str:
    """Sends a query to the FastMCP agent and returns the response."""
    headers = {"Content-Type": "application/json"}
    payload = {
        "tool_name": "sovereign_query",
        "tool_args": {"query": query}
    }
    try:
        response = requests.post(f"{MCP_SERVER_URL}/tool_call", headers=headers, data=json.dumps(payload))
        response.raise_for_status()  # Raise an exception for HTTP errors
        return response.json().get("result", "No result found in agent response.")
    except requests.exceptions.ConnectionError:
        return f"Error: Could not connect to FastMCP server at {MCP_SERVER_URL}. Is cortex_branch.py running?"
    except requests.exceptions.RequestException as e:
        return f"Error sending query to agent: {e}"
    except json.JSONDecodeError:
        return f"Error: Could not decode JSON response from agent. Response: {response.text}"

if __name__ == "__main__":
    print(f"--- Agent Manager Starting ---")
    
    # 1. Read instructions
    instructions = read_instructions(INSTRUCTIONS_FILE)
    if not instructions:
        print("Exiting manager due to missing or unreadable instructions.")
    else:
        print(f"Instructions loaded from {INSTRUCTIONS_FILE}:\n---\n{instructions[:200]}...\n---")
        
        # 2. Send query to agent
        print(f"\nSending query to agent at {MCP_SERVER_URL}...")
        agent_response = send_query_to_agent(instructions)
        
        # 3. Print agent's response
        print(f"\n--- Agent's Response ---\n{agent_response}\n------------------------")
