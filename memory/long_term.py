import json
import time
from pathlib import Path
from typing import Any


class LongTermMemory:
    """Persistent key-value store for facts, results, and task history."""

    def __init__(self, storage_path: str = ".agent_memory.json"):
        self._path = Path(storage_path)
        self._data: dict[str, Any] = self._load()

    def _load(self) -> dict[str, Any]:
        if self._path.exists():
            try:
                return json.loads(self._path.read_text())
            except json.JSONDecodeError:
                return {}
        return {}

    def _save(self) -> None:
        self._path.write_text(json.dumps(self._data, indent=2))

    def store(self, key: str, value: Any) -> None:
        self._data[key] = {"value": value, "timestamp": time.time()}
        self._save()

    def recall(self, key: str) -> Any | None:
        entry = self._data.get(key)
        return entry["value"] if entry else None

    def recall_all(self) -> dict[str, Any]:
        return {k: v["value"] for k, v in self._data.items()}

    def forget(self, key: str) -> None:
        self._data.pop(key, None)
        self._save()

    def clear(self) -> None:
        self._data = {}
        if self._path.exists():
            self._path.unlink()
