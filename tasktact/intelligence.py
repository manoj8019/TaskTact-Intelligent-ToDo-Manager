from datetime import date

PRIORITY_POINTS = {"Low": 10, "Medium": 20, "High": 30, "Critical": 40}
DIFFICULTY_POINTS = {"Easy": 10, "Medium": 6, "Hard": 2}
ENERGY_POINTS = {"Low": 2, "Medium": 6, "High": 10}

def task_score(task, daily_capacity_minutes=240):
    score = PRIORITY_POINTS.get(task.priority, 20)
    reasons = []
    if task.priority in ("High", "Critical"):
        reasons.append(f"{task.priority} priority")
    if task.deadline:
        days_left = (task.deadline - date.today()).days
        if days_left < 0:
            score += 40
            reasons.append(f"overdue by {abs(days_left)} day(s)")
        elif days_left == 0:
            score += 38
            reasons.append("due today")
        elif days_left <= 2:
            score += 30
            reasons.append("deadline is very close")
        elif days_left <= 5:
            score += 20
            reasons.append("deadline is approaching")
        elif days_left <= 10:
            score += 10
            reasons.append("deadline is within 10 days")
    else:
        reasons.append("no deadline set")
    score += DIFFICULTY_POINTS.get(task.difficulty, 6)
    if task.difficulty == "Easy":
        reasons.append("quick task that can be finished easily")
    if task.estimated_minutes <= 30:
        score += 8
        reasons.append("short task")
    elif task.estimated_minutes > daily_capacity_minutes:
        score -= 5
        reasons.append("takes longer than your daily capacity")
    score += ENERGY_POINTS.get(task.energy, 6)
    return max(0, min(100, score)), reasons

def recommend_next_task(tasks, daily_capacity_minutes=240):
    pending = [t for t in tasks if t.status == "Pending"]
    if not pending:
        return None, []
    ranked = sorted(
        ((task_score(t, daily_capacity_minutes), t) for t in pending),
        key=lambda pair: (pair[0][0], pair[1].deadline or date.max),
        reverse=True
    )
    score_and_reasons, task = ranked[0]
    return task, (score_and_reasons[0], score_and_reasons[1])

def deadline_category(task):
    if not task.deadline:
        return "No deadline"
    days = (task.deadline - date.today()).days
    if days < 0:
        return "Overdue"
    if days == 0:
        return "Critical"
    if days <= 2:
        return "Urgent"
    if days <= 5:
        return "Soon"
    return "Safe"

def workload_summary(tasks, daily_capacity_minutes=240):
    pending = [t for t in tasks if t.status == "Pending"]
    total = sum(t.estimated_minutes for t in pending)
    days_needed = total / daily_capacity_minutes if daily_capacity_minutes else 0
    return total, days_needed, len(pending)
