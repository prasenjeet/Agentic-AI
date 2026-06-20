"""Simulated web search tool — returns plausible stub results for demos.

In a production system this would call a real search API (e.g. Brave, Tavily).
"""
from typing import Any

TOOL_DEFINITION = {
    "name": "web_search",
    "description": (
        "Search the web for current information. "
        "Returns a list of relevant snippets with titles and URLs."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search query string.",
            },
            "max_results": {
                "type": "integer",
                "description": "Maximum number of results to return (default 3, max 5).",
                "default": 3,
            },
        },
        "required": ["query"],
    },
}

_SIMULATED_RESULTS: dict[str, list[dict[str, str]]] = {
    "default": [
        {
            "title": "Search Result 1",
            "url": "https://example.com/result1",
            "snippet": "This is a simulated search result demonstrating agentic tool use.",
        },
        {
            "title": "Search Result 2",
            "url": "https://example.com/result2",
            "snippet": "Agentic AI systems combine planning, tool use, and memory to solve complex tasks autonomously.",
        },
        {
            "title": "Search Result 3",
            "url": "https://example.com/result3",
            "snippet": "Key components of agentic AI: perceive environment, plan actions, execute tools, reflect on results.",
        },
    ],
    "agentic ai": [
        {
            "title": "What is Agentic AI? - Overview",
            "url": "https://example.com/agentic-ai-overview",
            "snippet": "Agentic AI refers to AI systems that can autonomously plan and execute multi-step tasks using tools and memory.",
        },
        {
            "title": "Agentic AI Patterns",
            "url": "https://example.com/agentic-patterns",
            "snippet": "Common patterns: ReAct (Reason + Act), Plan-and-Execute, Reflexion, and multi-agent collaboration.",
        },
        {
            "title": "Building Agents with Claude",
            "url": "https://example.com/claude-agents",
            "snippet": "Claude's tool use API enables agents that can call functions, process results, and chain multiple actions.",
        },
    ],
    "claude api": [
        {
            "title": "Claude API Documentation",
            "url": "https://docs.anthropic.com/claude",
            "snippet": "The Anthropic API provides access to Claude models with support for tool use, vision, and long context.",
        },
        {
            "title": "Tool Use with Claude",
            "url": "https://docs.anthropic.com/claude/tool-use",
            "snippet": "Claude can call tools by generating structured JSON, enabling it to interact with external systems.",
        },
    ],
}


class WebSearchTool:
    name = "web_search"
    definition = TOOL_DEFINITION

    def run(self, query: str, max_results: int = 3) -> dict[str, Any]:
        query_lower = query.lower()
        results = _SIMULATED_RESULTS.get("default")
        for key, data in _SIMULATED_RESULTS.items():
            if key != "default" and key in query_lower:
                results = data
                break

        max_results = min(max_results, 5)
        return {
            "query": query,
            "results": results[:max_results],
            "note": "Simulated results for demonstration purposes.",
        }
