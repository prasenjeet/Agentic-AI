"""Orchestrator — coordinates multiple specialized agents to complete complex goals."""
from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from utils import get_logger
from .planner_agent import PlannerAgent
from .researcher_agent import ResearcherAgent
from .coder_agent import CoderAgent

logger = get_logger(__name__)
console = Console()


class Orchestrator:
    """
    Top-level controller that:
      1. Uses PlannerAgent to decompose the goal into steps
      2. Dispatches each step to the appropriate specialized agent
      3. Collects and presents the final results
    """

    def __init__(self, model: str = "claude-haiku-4-5-20251001"):
        self.model = model
        self._planner = PlannerAgent(model=model)
        self._researcher = ResearcherAgent(model=model)
        self._coder = CoderAgent(model=model)

    def run(self, goal: str) -> dict[str, str]:
        """Execute a multi-agent workflow for the given goal."""
        console.print(Panel(f"[bold white]{goal}[/]", title="[bold blue]Goal[/]", border_style="blue"))

        # Phase 1: Planning
        console.print("\n[bold yellow]Phase 1: Planning[/bold yellow]")
        steps = self._planner.plan(goal)
        self._display_plan(steps)

        # Phase 2: Execution
        console.print("\n[bold yellow]Phase 2: Execution[/bold yellow]")
        results: dict[str, str] = {}
        completed: set[int] = set()

        for step in steps:
            step_id = step.get("id", 0)
            deps = step.get("depends_on", [])
            description = step.get("description", "")
            agent_name = step.get("agent", "researcher")

            if deps and not all(d in completed for d in deps):
                logger.warning(f"Skipping step {step_id} — dependencies not met: {deps}")
                continue

            console.print(f"\n[cyan]Step {step_id}:[/cyan] {description}")
            result = self._dispatch(agent_name, description, results)
            results[f"step_{step_id}"] = result
            completed.add(step_id)

        # Phase 3: Summary
        console.print("\n[bold yellow]Phase 3: Results[/bold yellow]")
        self._display_results(steps, results)
        return results

    def _dispatch(self, agent_name: str, task: str, context: dict[str, str]) -> str:
        context_str = ""
        if context:
            context_str = "\n\nContext from previous steps:\n" + "\n".join(
                f"- {k}: {v[:300]}" for k, v in context.items()
            )

        full_task = task + context_str

        if agent_name == "researcher":
            return self._researcher.research(full_task)
        elif agent_name == "coder":
            return self._coder.solve(full_task)
        elif agent_name == "planner":
            return self._planner.run(full_task)
        else:
            # Default to researcher for unknown agent types
            return self._researcher.research(full_task)

    def _display_plan(self, steps: list[dict]) -> None:
        table = Table(title="Execution Plan", border_style="yellow")
        table.add_column("Step", style="cyan", width=6)
        table.add_column("Description", style="white")
        table.add_column("Agent", style="green", width=14)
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

    def _display_results(self, steps: list[dict], results: dict[str, str]) -> None:
        for step in steps:
            step_id = step.get("id", 0)
            key = f"step_{step_id}"
            result = results.get(key, "[no result]")
            console.print(Panel(
                result[:1000] + ("..." if len(result) > 1000 else ""),
                title=f"[cyan]Step {step_id}:[/cyan] {step.get('description', '')[:60]}",
                border_style="cyan",
            ))
