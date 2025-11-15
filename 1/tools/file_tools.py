import json

def read_memory(path="memory.json"):
    try:
        with open(path, "r") as f:
            return json.load(f)
    except:
        return {}

def write_memory(data, path="memory.json"):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
