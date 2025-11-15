# StudySathi — Smart Daily Study Planner Agent  
### Capstone Project — Google Agents Intensive (Concierge Track)

## 📌 Problem  
Students waste time deciding what to study, managing tasks, and tracking progress. This reduces consistency and increases stress.

## 📌 Solution  
StudySathi is a **multi-agent system** that:
- Collects tasks
- Generates a daily study plan
- Tracks progress
- Stores memory in a persistent file (`memory.json`)

## 📌 Agents Used  
1. **TaskCollectorAgent** – saves tasks  
2. **PlannerAgent** – creates a daily schedule  
3. **TrackerAgent** – updates progress  

## 📌 Concepts Implemented  
✔ Multi-agent system  
✔ Memory (file-based Memory Bank)  
✔ Tools (custom File Tool)  
✔ Observability via memory logs  

## 📌 Run Locally  
```bash
python3 -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
