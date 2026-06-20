#!/usr/bin/env python3
"""
Agentic AI Demo — Interactive CLI
===================================
Run a goal through the full multi-agent pipeline from the command line.

Usage:
    python main.py                          # interactive prompt
    python main.py "your goal here"        # pass goal as argument
    python main.py --agent researcher "topic"  # use a specific agent
"""
import sys
import argparse
from pathlib import Path

from dotenv import load_dotenv
from rich.console import Console
from rich.prompt import Prompt

load_dotenv()

sys.path.insert(0, str(Path(__file__).parent))

from agents import Orchestrator, ResearcherAgent, CoderAgent, PlannerAgent

console = Console()

BANNER = """\
[bold blue]
╔═══════════════════════════════════════════╗
║         Agentic AI Demo System            ║
║  Plan → Research → Code → Orchestrate    ║
╚═══════════════════════════════════════════╝
[/bold blue]"""

AGENT_MAP = {
    "orchestrator": None,  # handled separately
    "researcher": ResearcherAgent,
    "coder": CoderAgent,
    "planner": PlannerAgent,
}


def run_orchestrator(goal: str) -> None:
    orch = Orchestrator()
    orch.run(goal)


def run_single_agent(agent_type: str, task: str) -> None:
    cls = AGENT_MAP.get(agent_type)
    if cls is None:
        console.print(f"[red]Unknown agent: {agent_type}[/red]")
        sys.exit(1)
    agent = cls()
    result = agent.run(task)
    console.print(f"\n[bold green]Result:[/bold green]\n{result}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Agentic AI Demo")
    parser.add_argument("goal", nargs="?", help="Goal or task to accomplish")
    parser.add_argument(
        "--agent",
        choices=list(AGENT_MAP.keys()),
        default="orchestrator",
        help="Which agent to use (default: orchestrator)",
    )
    args = parser.parse_args()

    console.print(BANNER)

    goal = args.goal
    if not goal:
        console.print("Enter a goal for the agent system to accomplish.")
        console.print("[dim]Examples:[/dim]")
        console.print("  [dim]• Research the history of AI and summarize key milestones[/dim]")
        console.print("  [dim]• Calculate the first 15 prime numbers and save them to a file[/dim]")
        console.print("  [dim]• Research quantum computing and write a Python simulation[/dim]\n")
        goal = Prompt.ask("[bold]Your goal[/bold]")

    if not goal.strip():
        console.print("[red]No goal provided. Exiting.[/red]")
        sys.exit(1)

    if args.agent == "orchestrator":
        run_orchestrator(goal)
    else:
        run_single_agent(args.agent, goal)


if __name__ == "__main__":
    main()
