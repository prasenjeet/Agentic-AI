"""
Example 4: Full Multi-Agent Pipeline
======================================
Demonstrates the Orchestrator coordinating PlannerAgent, ResearcherAgent,
and CoderAgent to complete a complex goal that no single agent could do alone.

This is the capstone example showing all agentic patterns together:
  - Task decomposition (planner)
  - Information gathering (researcher)
  - Computation and output (coder)
  - Result synthesis (orchestrator)

Run:
    python examples/04_multi_agent_pipeline.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from rich.console import Console

from agents import Orchestrator

load_dotenv()
console = Console()


def main():
    orchestrator = Orchestrator()

    goal = (
        "Analyze the Fibonacci sequence: research its mathematical properties and "
        "real-world applications, then write Python code to generate the first 20 "
        "Fibonacci numbers and calculate the golden ratio from them, and finally "
        "save a summary report combining both the research and the computed results."
    )

    results = orchestrator.run(goal)
    console.print(f"\n[dim]Completed {len(results)} step(s)[/dim]")


if __name__ == "__main__":
    main()
