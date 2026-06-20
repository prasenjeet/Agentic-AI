"""Planner agent — decomposes a high-level goal into an ordered list of steps."""
from __future__ import annotations

import json

from tools import KnowledgeBaseTool
from .base_agent import BaseAgent

_SYSTEM_PROMPT = """\
You are a strategic planning agent. Your job is to analyze a goal and break it down
into a clear, ordered sequence of concrete steps that other specialized agents can execute.

When given a task:
1. Think through what needs to happen to accomplish the goal
2. Use the knowledge_base tool to store your plan as key-value pairs:
   - "plan_steps": a JSON array of step objects, each with "id", "description", "agent", and "depends_on"
   - "plan_summary": a one-sentence summary of the overall plan
3. Return the plan as structured JSON so the orchestrator can parse it

Each step should specify which agent should execute it:
- "researcher": for information gathering, web searches, fact-finding
- "coder": for writing code, data analysis, computations
- "self": for tasks you can answer directly

Be specific and actionable. Prefer 3-6 steps for most tasks.
"""


class PlannerAgent(BaseAgent):
    def __init__(self, **kwargs):
        kb = KnowledgeBaseTool()
        super().__init__(
            name="PlannerAgent",
            system_prompt=_SYSTEM_PROMPT,
            tools=[kb],
            **kwargs,
        )
        self._kb = kb

    def plan(self, goal: str) -> list[dict]:
        """Return an ordered list of step dicts for the given goal."""
        self.run(
            f"Create a detailed plan to accomplish this goal:\n\n{goal}\n\n"
            "Store the plan in the knowledge base and return the JSON plan."
        )
        raw = self._kb.run("retrieve", key="plan_steps")
        if raw.get("found"):
            try:
                return json.loads(raw["value"])
            except json.JSONDecodeError:
                pass
        return [{"id": 1, "description": goal, "agent": "researcher", "depends_on": []}]
