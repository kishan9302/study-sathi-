# agents/task_agent.py
import json

def collect_tasks(user_input, memory_path="memory.json"):
    tasks = [t.strip() for t in user_input.split("\n") if t.strip()]

    # Try to read existing memory; if file missing or invalid JSON, start fresh
    try:
        with open(memory_path, "r") as f:
            mem = json.load(f)
            if not isinstance(mem, dict):
                # if file contains something else, reset to dict
                mem = {}
    except Exception:
        mem = {}

    # Ensure 'tasks' key exists and is a list
    mem.setdefault("tasks", [])

    # Append new tasks
    mem["tasks"].extend(tasks)

    # Save back to file
    try:
        with open(memory_path, "w") as f:
            json.dump(mem, f, indent=2)
    except Exception as e:
        # If write fails, raise a clearer error
        raise IOError(f"Failed to write memory file '{memory_path}': {e}")

    return tasks
