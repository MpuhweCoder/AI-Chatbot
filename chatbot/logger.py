"""Session conversation logging."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


class ConversationLogger:
    """Keeps the history in memory and persists it as JSON."""

    def __init__(self, log_dir: str | Path = "logs", persist: bool = True) -> None:
        self.persist = persist
        self.log_dir = Path(log_dir)
        self.session_id = datetime.now().strftime("%Y%m%d-%H%M%S")
        self.history: list[dict] = []

    def add(self, role: str, text: str, **meta) -> None:
        self.history.append(
            {"time": datetime.now().isoformat(timespec="seconds"), "role": role, "text": text, **meta}
        )

    def save(self) -> Path | None:
        if not self.persist or not self.history:
            return None
        self.log_dir.mkdir(parents=True, exist_ok=True)
        path = self.log_dir / f"session_{self.session_id}.json"
        path.write_text(json.dumps(self.history, indent=2, ensure_ascii=False), encoding="utf-8")
        return path
