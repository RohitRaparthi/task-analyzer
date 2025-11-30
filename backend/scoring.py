from datetime import date, datetime
from typing import Dict, List, Any, Tuple, Optional

DEFAULT_WEIGHTS = {
    "urgency": 0.4,
    "importance": 0.35,
    "effort": 0.15,
    "dependency": 0.1,
}

DATE_FORMATS = ("%Y-%m-%d", "%d-%m-%Y", "%Y/%m/%d")

def parse_date(d):
    if not d:
        return None
    if isinstance(d, date):
        return d
    if isinstance(d, str):
        for fmt in DATE_FORMATS:
            try:
                return datetime.strptime(d, fmt).date()
            except:
                pass
    return None


def detect_cycles(tasks: List[Dict]) -> Tuple[bool, List[List[str]]]:
    graph = {t["id"]: t.get("dependencies", []) for t in tasks}
    visited, stack = set(), []
    cycles = []

    def dfs(node):
        if node in stack:
            idx = stack.index(node)
            cycles.append(stack[idx:] + [node])
            return
        if node in visited:
            return
        visited.add(node)
        stack.append(node)
        for dep in graph.get(node, []):
            dfs(dep)
        stack.pop()

    for t in graph:
        dfs(t)

    return (len(cycles) > 0, cycles)


def urgency_score(due_raw):
    today = date.today()
    due = parse_date(due_raw)
    if not due:
        return 20, "No due date"

    delta = (due - today).days
    if delta < 0:
        return 100, f"Overdue by {-delta} days"
    if delta <= 3:
        return 90 + (3 - delta) * 3, f"Due soon ({delta} days)"
    if delta <= 14:
        return 60, f"Due within 2 weeks ({delta} days)"
    if delta <= 30:
        return 40, f"Due within 1 month"
    return 10, f"Far deadline ({delta} days)"

def importance_score(value):
    try:
        v = max(1, min(10, int(value)))
    except:
        v = 5
    return (v - 1) / 9 * 100, f"Importance {v}/10"

def effort_score(hours):
    try:
        h = float(hours)
    except:
        h = 1
    if h <= 1:
        return 95, "Quick win task"
    if h <= 3:
        return 70, "Small task"
    if h <= 8:
        return 50, "Medium task"
    return 25, "Large task"

def dependency_score(task_id, tasks):
    dependents = 0
    for t in tasks:
        if task_id in t.get("dependencies", []):
            dependents += 1
    score = min(100, dependents * 15)
    return score, f"Blocks {dependents} tasks" if dependents else "No blocking impact"


def calculate_score(task, tasks, weights):
    urg, urg_msg = urgency_score(task.get("due_date"))
    imp, imp_msg = importance_score(task.get("importance"))
    eff, eff_msg = effort_score(task.get("estimated_hours"))
    dep, dep_msg = dependency_score(task["id"], tasks)

    score = (
        urg * weights["urgency"] +
        imp * weights["importance"] +
        eff * weights["effort"] +
        dep * weights["dependency"]
    )

    return {
        "task": task,
        "score": round(score, 2),
        "components": {
            "urgency": urg,
            "importance": imp,
            "effort": eff,
            "dependency": dep,
        },
        "explanation": [urg_msg, imp_msg, eff_msg, dep_msg]
    }


STRATEGIES = {
    "Smart Balance": DEFAULT_WEIGHTS,
    "Fastest Wins": {"urgency": 0.1, "importance": 0.1, "effort": 0.7, "dependency": 0.1},
    "High Impact": {"urgency": 0.1, "importance": 0.75, "effort": 0.05, "dependency": 0.1},
    "Deadline Driven": {"urgency": 0.7, "importance": 0.2, "effort": 0.05, "dependency": 0.05},
}

def analyze(tasks: List[Dict], strategy: str):
    weights = STRATEGIES.get(strategy, DEFAULT_WEIGHTS)
    has_cycle, cycles = detect_cycles(tasks)
    scores = [calculate_score(t, tasks, weights) for t in tasks]
    scores.sort(key=lambda x: -x["score"])
    return {"has_cycle": has_cycle, "cycles": cycles, "results": scores}
