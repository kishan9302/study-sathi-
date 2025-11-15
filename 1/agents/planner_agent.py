import json
import datetime

def make_plan(memory_path="memory.json"):
    try:
        with open(memory_path, "r") as f:
            mem = json.load(f)
    except:
        mem = {"tasks": []}

    tasks = mem.get("tasks", [])
    today = datetime.date.today().isoformat()

    plan = []
    for task in tasks:
        plan.append({
            "task": task,
            "date": today,
            "duration_hours": 2
        })

    mem["last_plan"] = plan

    with open(memory_path, "w") as f:
        json.dump(mem, f, indent=2)

    return plan
