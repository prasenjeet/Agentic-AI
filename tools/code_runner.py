"""Sandboxed Python code execution tool."""
import io
import contextlib
import traceback
from typing import Any

TOOL_DEFINITION = {
    "name": "code_runner",
    "description": (
        "Execute Python code in a sandboxed environment and return stdout, "
        "stderr, and any returned value. Useful for data analysis, calculations, "
        "and generating structured output."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "code": {
                "type": "string",
                "description": "Python code to execute.",
            },
            "description": {
                "type": "string",
                "description": "Brief description of what this code does.",
            },
        },
        "required": ["code"],
    },
}

_SAFE_BUILTINS = {
    "abs": abs, "all": all, "any": any, "bin": bin, "bool": bool,
    "chr": chr, "dict": dict, "divmod": divmod, "enumerate": enumerate,
    "filter": filter, "float": float, "format": format, "frozenset": frozenset,
    "getattr": getattr, "hasattr": hasattr, "hash": hash, "hex": hex,
    "int": int, "isinstance": isinstance, "issubclass": issubclass,
    "iter": iter, "len": len, "list": list, "map": map, "max": max,
    "min": min, "next": next, "oct": oct, "ord": ord, "pow": pow,
    "print": print, "range": range, "repr": repr, "reversed": reversed,
    "round": round, "set": set, "slice": slice, "sorted": sorted,
    "str": str, "sum": sum, "tuple": tuple, "type": type, "zip": zip,
}


class CodeRunnerTool:
    name = "code_runner"
    definition = TOOL_DEFINITION

    def run(self, code: str, description: str = "") -> dict[str, Any]:
        stdout_buf = io.StringIO()
        stderr_buf = io.StringIO()
        local_ns: dict[str, Any] = {}

        try:
            with contextlib.redirect_stdout(stdout_buf), contextlib.redirect_stderr(stderr_buf):
                exec(compile(code, "<agent_code>", "exec"), {"__builtins__": _SAFE_BUILTINS}, local_ns)  # noqa: S102

            result = local_ns.get("result", None)
            return {
                "stdout": stdout_buf.getvalue(),
                "stderr": stderr_buf.getvalue(),
                "result": result,
                "success": True,
                "description": description,
            }
        except Exception:
            return {
                "stdout": stdout_buf.getvalue(),
                "stderr": traceback.format_exc(),
                "result": None,
                "success": False,
                "description": description,
            }
