from pathlib import Path
from typing import Any

TOOL_DEFINITION = {
    "name": "file_manager",
    "description": "Read from or write to files in the workspace directory.",
    "input_schema": {
        "type": "object",
        "properties": {
            "operation": {
                "type": "string",
                "enum": ["read", "write", "list", "delete"],
                "description": "Operation to perform on the file system.",
            },
            "path": {
                "type": "string",
                "description": "Relative file path within the workspace.",
            },
            "content": {
                "type": "string",
                "description": "Content to write (required for 'write' operation).",
            },
        },
        "required": ["operation", "path"],
    },
}

WORKSPACE = Path("workspace")


class FileManagerTool:
    name = "file_manager"
    definition = TOOL_DEFINITION

    def __init__(self):
        WORKSPACE.mkdir(exist_ok=True)

    def run(self, operation: str, path: str, content: str = "") -> dict[str, Any]:
        target = WORKSPACE / path
        try:
            if operation == "read":
                if not target.exists():
                    return {"error": f"File not found: {path}"}
                return {"content": target.read_text(), "path": path}

            elif operation == "write":
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content)
                return {"success": True, "path": path, "bytes_written": len(content)}

            elif operation == "list":
                base = WORKSPACE / path if path != "." else WORKSPACE
                if not base.exists():
                    return {"error": f"Directory not found: {path}"}
                entries = [str(p.relative_to(WORKSPACE)) for p in base.iterdir()]
                return {"entries": sorted(entries), "path": path}

            elif operation == "delete":
                if not target.exists():
                    return {"error": f"File not found: {path}"}
                target.unlink()
                return {"success": True, "path": path}

            else:
                return {"error": f"Unknown operation: {operation}"}
        except Exception as exc:
            return {"error": str(exc)}
