from collections import deque
from typing import Any


class ShortTermMemory:
    """Sliding window of recent messages for a single agent conversation."""

    def __init__(self, max_messages: int = 20):
        self._messages: deque[dict[str, Any]] = deque(maxlen=max_messages)

    def add(self, role: str, content: Any) -> None:
        self._messages.append({"role": role, "content": content})

    def get_all(self) -> list[dict[str, Any]]:
        return list(self._messages)

    def clear(self) -> None:
        self._messages.clear()

    def __len__(self) -> int:
        return len(self._messages)
