from datetime import date

def calculate_task_score(task):
    """
    Priority Algorithm (Smart Balance Mode)
    Higher score = Higher priority.
    Weighted based on:
        - Urgency
        - Importance
        - Effort (quick wins)
        - Dependencies
    """

    score = 0
    explanations = []

    today = date.today()
    due_date = task["due_date"]
    importance = task.get("importance", 5)
    hours = task.get("estimated_hours", 1)
    dependencies = task.get("dependencies", [])

    # --- 1. Urgency ---
    delta = (due_date - today).days

    if delta < 0:
        score += 100
        explanations.append("Task is overdue.")
    elif delta <= 2:
        score += 60
        explanations.append("Task is due very soon.")
    elif delta <= 7:
        score += 20
        explanations.append("Task deadline approaching.")
    else:
        explanations.append("Task has sufficient time remaining.")

    # --- 2. Importance ---
    score += importance * 5
    explanations.append(f"Importance level contributes {importance * 5} points.")

    # --- 3. Effort (Quick wins) ---
    if hours <= 2:
        score += 15
        explanations.append("Quick win (low effort).")
    elif hours >= 8:
        score -= 10
        explanations.append("High effort task (small penalty).")

    # --- 4. Dependencies ---
    if len(dependencies) > 0:
        score += 10
        explanations.append("Task has dependencies (it blocks other tasks).")

    return score, explanations
