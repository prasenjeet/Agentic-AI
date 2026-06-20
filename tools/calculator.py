import math
from typing import Any


TOOL_DEFINITION = {
    "name": "calculator",
    "description": (
        "Perform arithmetic and mathematical calculations. "
        "Supports basic operations (+, -, *, /), powers (**), "
        "and math functions (sqrt, log, sin, cos, etc.)."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "expression": {
                "type": "string",
                "description": "A valid Python math expression, e.g. '2 ** 10' or 'math.sqrt(144)'",
            }
        },
        "required": ["expression"],
    },
}


class CalculatorTool:
    name = "calculator"
    definition = TOOL_DEFINITION

    def run(self, expression: str) -> dict[str, Any]:
        allowed = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
        allowed["__builtins__"] = {}
        try:
            result = eval(expression, allowed)  # noqa: S307
            return {"result": result, "expression": expression}
        except Exception as exc:
            return {"error": str(exc), "expression": expression}
