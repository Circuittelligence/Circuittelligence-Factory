import json
import os
import time
from typing import Dict, Any

# Define the local path for persistent memory storage. 
# NOTE: This uses a local file (JSON) to honor the "local for now" instruction.
# For production/cloud deployment, this would be replaced by Firestore or Oracle DB.
MEMORY_FILE = "agent_memory.json"

class CircuittelligenceAgent:
    """
    The core agent class for Circuittelligence.
    Includes logic for persistent memory and structured task execution (the harness).
    """

    def __init__(self, agent_id: str):
        self.agent_id = agent_id
        self.memory: Dict[str, Any] = self._load_memory()
        print(f"Agent {self.agent_id} initialized. Memory size: {len(self.memory.keys())} items.")

    def _load_memory(self) -> Dict[str, Any]:
        """Loads the agent's state and history from local storage."""
        if os.path.exists(MEMORY_FILE):
            with open(MEMORY_FILE, 'r') as f:
                try:
                    # Load all agents' memories, then isolate this agent's slice
                    all_memories = json.load(f)
                    return all_memories.get(self.agent_id, {})
                except json.JSONDecodeError:
                    print(f"Warning: Failed to decode memory file. Starting fresh.")
                    return {}
        return {}

    def _save_memory(self):
        """Saves the agent's current state and history to local storage."""
        # Load the whole file first to update only this agent's segment
        all_memories = {}
        if os.path.exists(MEMORY_FILE):
             with open(MEMORY_FILE, 'r') as f:
                try:
                    all_memories = json.load(f)
                except json.JSONDecodeError:
                    pass # Ignore if corrupted, will overwrite

        all_memories[self.agent_id] = self.memory
        
        with open(MEMORY_FILE, 'w') as f:
            json.dump(all_memories, f, indent=4)
        print(f"Memory saved for Agent {self.agent_id}.")

    # --- CORE PERSISTENCE FUNCTIONS ---

    def remember(self, key: str, value: Any):
        """Stores a piece of information in the agent's persistent memory."""
        self.memory[key] = value
        self.memory['last_update'] = time.time()
        self._save_memory()

    def recall(self, key: str) -> Any:
        """Retrieves information from persistent memory."""
        return self.memory.get(key, None)

    # --- EXECUTION HARNESS (The Structured Loop) ---

    def execute_task_harness(self, task_instruction: str) -> Dict[str, Any]:
        """
        The structured harness that governs the agent's execution loop.
        This provides predictable input/output (I/O) control.
        """
        print(f"\n--- HARNESS START: {time.strftime('%Y-%m-%d %H:%M:%S')} ---")
        
        # 1. State Check: Recall previous context relevant to the task
        last_context = self.recall("last_executed_task")
        if last_context:
            print(f"RECALL: Found previous task context: '{last_context['instruction'][:30]}...'")

        # 2. Logic Execution: (Placeholder for actual AI/compute logic)
        print(f"EXECUTION: Running logic for instruction: '{task_instruction}'")
        
        # Simulate processing time
        time.sleep(0.5)

        # 3. Decision Output: Determine the outcome
        result = {
            "status": "COMPLETED",
            "timestamp": time.time(),
            "output_hash": hash(task_instruction),
            "summary": f"Task processed successfully, ready for next step.",
        }

        # 4. Persistence Update: Save current result for future context
        self.remember("last_executed_task", {
            "instruction": task_instruction,
            "result": result
        })
        
        print("--- HARNESS END ---")
        return result

# --- CLI EXECUTION EXAMPLE ---

if __name__ == "__main__":
    # The 'master' agent identity
    master_agent_id = "CIRCUIT-ALPHA-001"
    
    # Initialize the agent (this loads memory from agent_memory.json)
    agent = CircuittelligenceAgent(master_agent_id)

    # --- Test 1: Simple execution and persistence ---
    first_task = "Analyze the current state of local file system health."
    print("\n--- Running First Task ---")
    agent.execute_task_harness(first_task)
    
    # Check if memory was saved
    recalled = agent.recall("last_executed_task")
    print(f"\nVerification: Recalled last instruction: {recalled['instruction']}")
    
    # --- Test 2: Execution showing recall/context ---
    time.sleep(1)
    second_task = "Based on the system health analysis, prepare a deployment manifest."
    print("\n--- Running Second Task (with context) ---")
    agent.execute_task_harness(second_task)

    # This creates the file 'agent_memory.json' in the same directory.