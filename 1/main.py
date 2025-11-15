from agents.task_agent import collect_tasks
from agents.planner_agent import make_plan
from agents.tracker_agent import update_progress
from tools.file_tools import read_memory

def demo_flow():
    print("\n===== StudySathi - Smart Study Planner Agent =====\n")

    user_input = """Math: Integrals practice
Chemistry: Electrochemistry notes
CS: Implement linked list"""

    print("📌 Collecting tasks...")
    tasks = collect_tasks(user_input)
    print("➡️ Tasks saved:", tasks)

    print("\n📌 Creating plan...")
    plan = make_plan()
    print("➡️ Study Plan:", plan)

    if tasks:
        update_progress(tasks[0], "in-progress")
        print(f"\n📌 Marked progress: {tasks[0]} → in-progress")

    print("\n📌 Current memory.json:")
    print(read_memory())
    print("\n===== Demo Completed =====")

if __name__ == "__main__":
    demo_flow()

