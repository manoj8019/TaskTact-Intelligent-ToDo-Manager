from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt

console = Console()

def header():
    console.clear()
    console.print(Panel.fit(
        "[bold cyan]TASKTACT[/bold cyan] [white]- Intelligent To-Do Manager[/white]\n"
        "[dim]Plan smarter. Prioritize better. Get things done.[/dim]",
        border_style="cyan"))

def menu():
    table = Table(title="MAIN MENU", border_style="cyan")
    table.add_column("Option", style="bold yellow", justify="center")
    table.add_column("Action")
    for a, b in [
        ("1", "Add a task"), ("2", "View all tasks"), ("3", "Update a task"),
        ("4", "Delete a task"), ("5", "Mark task as completed"),
        ("6", "Intelligent recommendation"), ("7", "Deadline rescue"),
        ("8", "Workload analysis"), ("9", "Productivity dashboard"), ("0", "Exit")
    ]:
        table.add_row(a, b)
    console.print(table)

def ask_date():
    raw = Prompt.ask("Deadline (YYYY-MM-DD, blank for none)", default="").strip()
    if not raw:
        return None
    try:
        return datetime.strptime(raw, "%Y-%m-%d").date()
    except ValueError:
        console.print("[red]Invalid date. Please use YYYY-MM-DD.[/red]")
        return ask_date()

def add_task_prompt():
    title = Prompt.ask("Task title").strip()
    while not title:
        console.print("[red]Title cannot be empty.[/red]")
        title = Prompt.ask("Task title").strip()
    description = Prompt.ask("Description", default="")
    category = Prompt.ask("Category", default="General")
    priority = Prompt.ask("Priority", choices=["Low", "Medium", "High", "Critical"], default="Medium")
    difficulty = Prompt.ask("Difficulty", choices=["Easy", "Medium", "Hard"], default="Medium")
    minutes = IntPrompt.ask("Estimated effort in minutes", default=30)
    while minutes <= 0:
        console.print("[red]Effort must be greater than zero.[/red]")
        minutes = IntPrompt.ask("Estimated effort in minutes", default=30)
    deadline = ask_date()
    energy = Prompt.ask("Energy required", choices=["Low", "Medium", "High"], default="Medium")
    return dict(title=title, description=description, category=category, priority=priority,
                difficulty=difficulty, estimated_minutes=minutes, deadline=deadline, energy=energy)

def show_tasks(tasks):
    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return
    table = Table(title="YOUR TASKS")
    for col in ["ID", "Title", "Category", "Priority", "Difficulty", "Effort", "Deadline", "Status"]:
        table.add_column(col)
    for t in tasks:
        table.add_row(str(t.id), t.title, t.category, t.priority, t.difficulty,
                      f"{t.estimated_minutes}m", str(t.deadline or "-"), t.status)
    console.print(table)

def ask_id(label="Task ID"):
    return IntPrompt.ask(label)

def pause():
    Prompt.ask("\nPress Enter to return to menu", default="")
