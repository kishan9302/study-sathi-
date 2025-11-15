import json

def update_progress(task, status, memory_path="memory.json"):
    try:
        with open(memory_path, "r") as f:
            mem = json.load(f)
    except:
        mem = {}

    mem.setdefault("progress", []).append({
        "task": task,
        "status": status
    })

    with open(memory_path, "w") as f:
        json.dump(mem, f, indent=2)

    return True
