"""Base agent implementing the core agentic loop: perceive → plan → act → reflect."""
from __future__ import annotations

import json
from typing import Any

import anthropic

from memory import ShortTermMemory
from utils import get_logger

logger = get_logger(__name__)

# Stop the loop after this many iterations to prevent runaway agents
MAX_ITERATIONS = 15


class BaseAgent:
    """
    Runs the tool-use agentic loop for a single agent persona.

    Each iteration:
      1. Sends current messages + tool definitions to the model
      2. If the model returns tool_use blocks, executes each tool
      3. Appends tool results and loops
      4. Stops when the model returns a final text-only response
    """

    def __init__(
        self,
        name: str,
        system_prompt: str,
        tools: list[Any] | None = None,
        model: str = "claude-haiku-4-5-20251001",
        max_tokens: int = 4096,
    ):
        self.name = name
        self.system_prompt = system_prompt
        self.tools = tools or []
        self.model = model
        self.max_tokens = max_tokens
        self.memory = ShortTermMemory()
        self._client = anthropic.Anthropic()
        self._tool_map: dict[str, Any] = {t.name: t for t in self.tools}

    @property
    def tool_definitions(self) -> list[dict[str, Any]]:
        return [t.definition for t in self.tools]

    def run(self, user_message: str) -> str:
        """Run the agentic loop on a user message and return the final response."""
        logger.info(f"[bold cyan]{self.name}[/] received task: {user_message[:120]}")
        self.memory.add("user", user_message)

        for iteration in range(MAX_ITERATIONS):
            response = self._call_model()
            stop_reason = response.stop_reason

            if stop_reason == "end_turn":
                final_text = self._extract_text(response)
                self.memory.add("assistant", response.content)
                logger.info(f"[bold cyan]{self.name}[/] finished after {iteration + 1} iteration(s)")
                return final_text

            elif stop_reason == "tool_use":
                self.memory.add("assistant", response.content)
                tool_results = self._execute_tools(response)
                self.memory.add("user", tool_results)

            else:
                logger.warning(f"Unexpected stop_reason: {stop_reason}")
                break

        return "Agent reached maximum iterations without a final answer."

    def _call_model(self) -> anthropic.types.Message:
        kwargs: dict[str, Any] = {
            "model": self.model,
            "max_tokens": self.max_tokens,
            "system": self.system_prompt,
            "messages": self.memory.get_all(),
        }
        if self.tool_definitions:
            kwargs["tools"] = self.tool_definitions
        return self._client.messages.create(**kwargs)

    def _execute_tools(self, response: anthropic.types.Message) -> list[dict[str, Any]]:
        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue
            tool_name = block.name
            tool_input = block.input
            logger.info(f"  [yellow]→ tool call:[/] {tool_name}({json.dumps(tool_input)[:120]})")

            tool = self._tool_map.get(tool_name)
            if tool is None:
                output = {"error": f"Unknown tool: {tool_name}"}
            else:
                try:
                    output = tool.run(**tool_input)
                except Exception as exc:
                    output = {"error": str(exc)}

            logger.info(f"  [green]← result:[/] {json.dumps(output)[:120]}")
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(output),
            })
        return results

    @staticmethod
    def _extract_text(response: anthropic.types.Message) -> str:
        parts = [block.text for block in response.content if hasattr(block, "text")]
        return "\n".join(parts).strip()
