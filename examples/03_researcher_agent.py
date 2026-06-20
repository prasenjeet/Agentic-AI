"""
Example 3: Researcher Agent
============================
Demonstrates the ResearcherAgent performing multi-step web searches,
synthesizing information, and storing findings in the knowledge base.

Run:
    python examples/03_researcher_agent.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

from agents import ResearcherAgent

load_dotenv()
console = Console()


def main():
    researcher = ResearcherAgent()

    topic = (
        "What is agentic AI? Explain the key components (planning, tool use, memory, "
        "reflection), common architectural patterns like ReAct and Plan-and-Execute, "
        "and give examples of real-world applications."
    )

    console.print(Panel(topic, title="[bold blue]Research Topic[/bold blue]", border_style="blue"))
    console.print("\n[yellow]Researching...[/yellow]\n")

    result = researcher.research(topic)

    console.print(Panel(result, title="[bold green]Research Summary[/bold green]", border_style="green"))


if __name__ == "__main__":
    main()
