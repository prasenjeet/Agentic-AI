"""Researcher agent — gathers information using search and stores findings."""
from tools import WebSearchTool, KnowledgeBaseTool
from .base_agent import BaseAgent

_SYSTEM_PROMPT = """\
You are a research agent specializing in gathering and synthesizing information.

Your workflow:
1. Identify what information is needed to answer the question
2. Use web_search to find relevant information (search multiple angles if needed)
3. Store key findings in the knowledge_base with descriptive keys
4. Synthesize the information into a clear, factual summary
5. Always cite which search results you used

Be thorough but concise. Store intermediate findings so other agents can use them.
If the question requires multiple searches, perform them all before synthesizing.
"""


class ResearcherAgent(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(
            name="ResearcherAgent",
            system_prompt=_SYSTEM_PROMPT,
            tools=[WebSearchTool(), KnowledgeBaseTool()],
            **kwargs,
        )

    def research(self, topic: str) -> str:
        return self.run(f"Research the following topic and provide a comprehensive summary:\n\n{topic}")
