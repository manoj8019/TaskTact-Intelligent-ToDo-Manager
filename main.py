from rich.prompt import Prompt, IntPrompt
from rich.panel import Panel
from tasktact.database import initialize_database
from tasktact import service
from tasktact.ui import console, header, menu, add_task_prompt, show_tasks, ask_id, pause
from tasktact.intelligence import recommend_next_task, deadline_category, workload_summary

CAPACITY = 240

def dashboard(tasks):
    total = len(tasks)
    completed = sum(t.status == "Completed" for t in tasks)
    pending = total - completed
    overdue = sum(t.status == "Pending" and deadline_category(t) == "Overdue" for t in tasks)
    rate = completed / total * 100 if total else 0
    console.print(Panel(
        f"[bold]Total tasks:[/bold] {total}\n[green]Completed:[/green] {completed}\n"
        f"[yellow]Pending:[/yellow] {pending}\n[red]Overdue:[/red] {overdue}\n"
        f"[cyan]Completion rate:[/cyan] {rate:.1f}%",
        title="PRODUCTIVITY DASHBOARD", border_style="cyan"))

def deadline_rescue(tasks):
    groups = {"Overdue": [], "Critical": [], "Urgent": [], "Soon": [], "Safe": [], "No deadline": []}
    for task in tasks:
        if task.status == "Pending":
            groups[deadline_category(task)].append(task)
    for name, items in groups.items():
        console.print(f"\n[bold]{name} ({len(items)})[/bold]")
        for task in items:
            console.print(f"  #{task.id} {task.title} - {task.deadline or 'No deadline'}")

def update_flow():
    task_id = ask_id()
    task = service.get_task(task_id)
    if not task:
        console.print("[red]Task not found.[/red]")
        return
    console.print(f"Editing: [bold]{task.title}[/bold]")
    title = Prompt.ask("Title", default=task.title)
    category = Prompt.ask("Category", default=task.category)
    priority = Prompt.ask("Priority", choices=["Low", "Medium", "High", "Critical"], default=task.priority)
    difficulty = Prompt.ask("Difficulty", choices=["Easy", "Medium", "Hard"], default=task.difficulty)
    minutes = IntPrompt.ask("Estimated minutes", default=task.estimated_minutes)
    energy = Prompt.ask("Energy", choices=["Low", "Medium", "High"], default=task.energy)
    service.update_task(task_id, title=title, category=category, priority=priority,
                        difficulty=difficulty, estimated_minutes=max(1, minutes), energy=energy)
    console.print("[green]Task updated.[/green]")

def main():
    initialize_database()
    while True:
        header()
        menu()
        choice = Prompt.ask("Choose an option", choices=[str(i) for i in range(10)])
        tasks = service.all_tasks()
        if choice == "1":
            task = service.add_task(**add_task_prompt())
            console.print(f"[green]Task #{task.id} added successfully.[/green]")
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            update_flow()
        elif choice == "4":
            console.print("[green]Task deleted.[/green]" if service.delete_task(ask_id()) else "[red]Task not found.[/red]")
        elif choice == "5":
            console.print("[green]Task marked as completed.[/green]" if service.complete_task(ask_id()) else "[red]Task not found or already completed.[/red]")
        elif choice == "6":
            task, result = recommend_next_task(tasks, CAPACITY)
            if not task:
                console.print("[yellow]No pending tasks. Add a task first.[/yellow]")
            else:
                score, reasons = result
                console.print(Panel(
                    f"[bold cyan]{task.title}[/bold cyan]\nScore: [bold yellow]{score}/100[/bold yellow]\n"
                    + "\n".join(f"• {reason}" for reason in reasons),
                    title="SMART NEXT-TASK RECOMMENDATION", border_style="green"))
        elif choice == "7":
            deadline_rescue(tasks)
        elif choice == "8":
            total, days, count = workload_summary(tasks, CAPACITY)
            console.print(Panel(
                f"Pending tasks: {count}\nEstimated pending effort: {total} minutes ({total/60:.1f} hours)\n"
                f"Daily productive capacity: {CAPACITY/60:.1f} hours\nEstimated workdays required: {days:.1f}",
                title="WORKLOAD ANALYSIS", border_style="blue"))
        elif choice == "9":
            dashboard(tasks)
        elif choice == "0":
            console.print("[bold cyan]Thank you for using TaskTact. Stay productive![/bold cyan]")
            break
        pause()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]TaskTact closed safely.[/yellow]")
