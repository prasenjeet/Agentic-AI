"""Simple in-memory knowledge base tool for storing and retrieving facts."""
from typing import Any

TOOL_DEFINITION = {
    "name": "knowledge_base",
    "description": (
        "Store and retrieve facts, intermediate results, and notes across agent steps. "
        "Use 'store' to save information and 'retrieve' to look it up later."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "operation": {
                "type": "string",
                "enum": ["store", "retrieve", "list", "clear"],
                "description": "Operation to perform.",
            },
            "key": {
                "type": "string",
                "description": "Key to store or retrieve (required for store/retrieve).",
            },
            "value": {
                "type": "string",
                "description": "Value to store (required for 'store' operation).",
            },
        },
        "required": ["operation"],
    },
}


class KnowledgeBaseTool:
    name = "knowledge_base"
    definition = TOOL_DEFINITION

    def __init__(self):
        self._store: dict[str, str] = {}

    def run(self, operation: str, key: str = "", value: str = "") -> dict[str, Any]:
        if operation == "store":
            if not key:
                return {"error": "Key is required for store operation"}
            self._store[key] = value
            return {"success": True, "key": key, "stored": True}

        elif operation == "retrieve":
            if not key:
                return {"error": "Key is required for retrieve operation"}
            val = self._store.get(key)
            if val is None:
                return {"found": False, "key": key}
            return {"found": True, "key": key, "value": val}

        elif operation == "list":
            return {"keys": list(self._store.keys()), "count": len(self._store)}

        elif operation == "clear":
            self._store.clear()
            return {"success": True, "cleared": True}

        else:
            return {"error": f"Unknown operation: {operation}"}
