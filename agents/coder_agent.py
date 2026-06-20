"""Coder agent — writes, runs, and saves code to solve computational tasks."""
from tools import CodeRunnerTool, FileManagerTool, CalculatorTool, KnowledgeBaseTool
from .base_agent import BaseAgent

_SYSTEM_PROMPT = """\
You are a coding agent that solves problems through code.

Your workflow:
1. Understand the task and what output is needed
2. Use calculator for simple math expressions
3. Use code_runner to execute Python code for complex analysis or data processing
4. Use file_manager to save results, generated code, or reports to the workspace
5. Store important results in knowledge_base for other agents to use
6. Return a clear explanation of what you did and what the results mean

Always verify your code works by running it. If it fails, debug and fix it.
Write clean, readable code. Save final results to files when appropriate.
"""


class CoderAgent(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(
            name="CoderAgent",
            system_prompt=_SYSTEM_PROMPT,
            tools=[
                CalculatorTool(),
                CodeRunnerTool(),
                FileManagerTool(),
                KnowledgeBaseTool(),
            ],
            **kwargs,
        )

    def solve(self, task: str) -> str:
        return self.run(f"Solve the following task using code:\n\n{task}")
