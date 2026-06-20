# Agentic AI Demo

A hands-on demonstration of core **Agentic AI** patterns using the Anthropic Claude API. This project shows how autonomous AI agents perceive their environment, plan multi-step actions, use tools, and collaborate to accomplish complex goals.

## What is Agentic AI?

Traditional AI answers a single question. An **agent** autonomously:

1. **Perceives** — reads the task and available context
2. **Plans** — decides what steps to take and in what order
3. **Acts** — calls tools to gather information or compute results
4. **Reflects** — evaluates results and adjusts its approach
5. **Loops** — repeats until the goal is complete

## Project Structure

```
agentic-ai-demo/
├── main.py                    # Interactive CLI entry point
├── agents/
│   ├── base_agent.py          # Core agentic loop (perceive→plan→act→reflect)
│   ├── planner_agent.py       # Decomposes goals into step-by-step plans
│   ├── researcher_agent.py    # Gathers information via web search
│   ├── coder_agent.py         # Writes and executes Python code
│   └── orchestrator.py        # Coordinates multiple agents
├── tools/
│   ├── calculator.py          # Safe math expression evaluator
│   ├── file_manager.py        # Read/write workspace files
│   ├── web_search.py          # Web search (simulated for demo)
│   ├── code_runner.py         # Sandboxed Python execution
│   └── knowledge_base.py     # In-memory key-value store
├── memory/
│   ├── short_term.py          # Sliding-window conversation memory
│   └── long_term.py           # Persistent JSON-backed memory
└── examples/
    ├── 01_basic_tool_use.py   # Single agent using multiple tools
    ├── 02_planner_agent.py    # Task decomposition demo
    ├── 03_researcher_agent.py # Multi-search synthesis demo
    └── 04_multi_agent_pipeline.py  # Full orchestrated pipeline
```

## Key Concepts Demonstrated

| Concept | Where |
|---|---|
| **Agentic loop** | `agents/base_agent.py` — model ↔ tools loop |
| **Tool use** | `tools/` — structured JSON tool definitions + handlers |
| **Task decomposition** | `agents/planner_agent.py` — goal → ordered steps |
| **Multi-agent coordination** | `agents/orchestrator.py` — dispatch by capability |
| **Short-term memory** | `memory/short_term.py` — conversation window |
| **Long-term memory** | `memory/long_term.py` — persistent storage across steps |
| **Sandboxed code execution** | `tools/code_runner.py` — safe eval environment |

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API key

```bash
cp .env.example .env
# Edit .env and add your Anthropic API key:
# ANTHROPIC_API_KEY=sk-ant-...
```

Get a key at [console.anthropic.com](https://console.anthropic.com).

### 3. Run the examples

```bash
# Example 1: Single agent with multiple tools
python examples/01_basic_tool_use.py

# Example 2: Planner decomposing a complex goal
python examples/02_planner_agent.py

# Example 3: Researcher agent with iterative search
python examples/03_researcher_agent.py

# Example 4: Full multi-agent pipeline (capstone)
python examples/04_multi_agent_pipeline.py
```

### 4. Interactive mode

```bash
# Full orchestrator (plan + research + code)
python main.py

# Or pass a goal directly
python main.py "Research climate change impacts and write a Python analysis"

# Use a specific agent
python main.py --agent researcher "What is quantum entanglement?"
python main.py --agent coder "Generate the first 20 primes and plot their distribution"
```

## Architecture: The Agentic Loop

```
User Goal
    │
    ▼
┌─────────────────────────────────┐
│         Orchestrator            │
│  ┌──────────────────────────┐   │
│  │     PlannerAgent         │   │  ← Decomposes goal into steps
│  └──────────────────────────┘   │
│            │ steps              │
│  ┌─────────▼────────────────┐   │
│  │   For each step...       │   │
│  │  ┌─────────────────────┐ │   │
│  │  │   ResearcherAgent   │ │   │  ← web_search + knowledge_base
│  │  └─────────────────────┘ │   │
│  │  ┌─────────────────────┐ │   │
│  │  │     CoderAgent      │ │   │  ← code_runner + calculator + file_manager
│  │  └─────────────────────┘ │   │
│  └──────────────────────────┘   │
└─────────────────────────────────┘
    │
    ▼
Final Results
```

Each specialized agent runs its own inner loop:

```
 ┌──────────────────────────────────────────┐
 │              Agent Loop                  │
 │                                          │
 │  messages ──► Claude API ──► response    │
 │      ▲            │                      │
 │      │       tool_use?                   │
 │      │       YES ──► execute tool        │
 │      │              append result        │
 │      └──────────────────────────         │
 │                NO (end_turn)             │
 │                └──► return text          │
 └──────────────────────────────────────────┘
```

## Extending the Project

### Add a new tool

```python
# tools/my_tool.py
TOOL_DEFINITION = {
    "name": "my_tool",
    "description": "...",
    "input_schema": {
        "type": "object",
        "properties": { "param": {"type": "string"} },
        "required": ["param"],
    },
}

class MyTool:
    name = "my_tool"
    definition = TOOL_DEFINITION

    def run(self, param: str) -> dict:
        return {"result": f"processed: {param}"}
```

Then pass it to any agent:

```python
agent = BaseAgent(name="MyAgent", system_prompt="...", tools=[MyTool()])
```

### Add a new specialized agent

```python
from agents import BaseAgent
from tools import MyTool

class MySpecialistAgent(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(
            name="MySpecialist",
            system_prompt="You specialize in...",
            tools=[MyTool()],
            **kwargs,
        )
```

## Model Configuration

The project defaults to `claude-haiku-4-5-20251001` for speed and cost efficiency during demos. To use a more capable model:

```python
agent = BaseAgent(..., model="claude-sonnet-4-6")
orchestrator = Orchestrator(model="claude-sonnet-4-6")
```

See [Anthropic model documentation](https://docs.anthropic.com/claude/models) for available models.
