"""
Example 1: Basic Tool Use
=========================
Demonstrates a single agent using multiple tools in one agentic loop.
The agent autonomously decides which tools to call and in what order.

Run:
    python examples/01_basic_tool_use.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

from agents import BaseAgent
from tools import CalculatorTool, FileManagerTool, KnowledgeBaseTool

load_dotenv()
console = Console()

SYSTEM_PROMPT = """\
You are a helpful assistant with access to tools for math and file operations.
Use them whenever they would help answer the user's question accurately.
Always show your reasoning before calling a tool.
"""


def main():
    agent = BaseAgent(
        name="ToolDemoAgent",
        system_prompt=SYSTEM_PROMPT,
        tools=[CalculatorTool(), FileManagerTool(), KnowledgeBaseTool()],
    )

    task = (
        "Calculate the compound interest on a $10,000 investment at 7% annual rate "
        "compounded monthly for 10 years. Then save the result to a file called "
        "'investment_result.txt' and store the final amount in the knowledge base "
        "under the key 'final_investment_value'."
    )

    console.print(Panel(task, title="[bold blue]Task[/bold blue]", border_style="blue"))
    result = agent.run(task)
    console.print(Panel(result, title="[bold green]Agent Response[/bold green]", border_style="green"))


if __name__ == "__main__":
    main()
