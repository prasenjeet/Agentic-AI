"""
Example 2: Planner Agent
========================
Demonstrates the PlannerAgent breaking a complex goal into structured steps.
Shows how agentic systems decompose tasks before executing them.

Run:
    python examples/02_planner_agent.py
"""
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agents import PlannerAgent

load_dotenv()
console = Console()


def main():
    planner = PlannerAgent()

    goal = (
        "Build a report on the top 3 renewable energy sources: "
        "research each one, calculate their current global capacity, "
        "compare them, and save the final report as a markdown file."
    )

    console.print(Panel(goal, title="[bold blue]Goal[/bold blue]", border_style="blue"))
    console.print("\n[yellow]Planning...[/yellow]\n")

    steps = planner.plan(goal)

    table = Table(title="Generated Plan", border_style="yellow", show_lines=True)
    table.add_column("ID", style="cyan", width=4)
    table.add_column("Step Description", style="white")
    table.add_column("Agent", style="green", width=12)
    table.add_column("Depends On", style="dim", width=12)

    for step in steps:
        deps = ", ".join(str(d) for d in step.get("depends_on", [])) or "—"
        table.add_row(
            str(step.get("id", "?")),
            step.get("description", ""),
            step.get("agent", "?"),
            deps,
        )

    console.print(table)
    console.print(f"\n[dim]Raw plan JSON:[/dim]\n{json.dumps(steps, indent=2)}")


if __name__ == "__main__":
    main()
