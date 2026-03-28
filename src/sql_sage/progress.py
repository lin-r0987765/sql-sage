"""學習進度追蹤器。"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field, asdict
from datetime import datetime
from pathlib import Path
from typing import Optional


@dataclass
class AttemptRecord:
    """一次作答紀錄。"""
    challenge_id: str
    sql: str
    passed: bool
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())


@dataclass
class ProgressData:
    """整體進度資料。"""
    completed: dict[str, bool] = field(default_factory=dict)
    attempts: list[dict] = field(default_factory=list)
    hints_used: dict[str, int] = field(default_factory=dict)
    total_time_seconds: float = 0.0
    started_at: Optional[str] = None


class ProgressTracker:
    """進度追蹤器，支援 JSON 檔案持久化。"""

    DEFAULT_PATH = Path.home() / ".sql-sage" / "progress.json"

    def __init__(self, path: Optional[Path] = None):
        self.path = path or self.DEFAULT_PATH
        self.data = ProgressData()
        self._load()

    def _load(self) -> None:
        """從檔案載入進度。"""
        if self.path.exists():
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    raw = json.load(f)
                    self.data = ProgressData(
                        completed=raw.get("completed", {}),
                        attempts=raw.get("attempts", []),
                        hints_used=raw.get("hints_used", {}),
                        total_time_seconds=raw.get("total_time_seconds", 0.0),
                        started_at=raw.get("started_at"),
                    )
            except (json.JSONDecodeError, KeyError):
                self.data = ProgressData()

    def save(self) -> None:
        """儲存進度至檔案。"""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(asdict(self.data), f, ensure_ascii=False, indent=2)

    def record_attempt(self, challenge_id: str, sql: str, passed: bool) -> None:
        """記錄一次作答。"""
        record = AttemptRecord(
            challenge_id=challenge_id, sql=sql, passed=passed
        )
        self.data.attempts.append(asdict(record))
        if passed:
            self.data.completed[challenge_id] = True
        self.save()

    def record_hint(self, challenge_id: str) -> None:
        """記錄使用了一次提示。"""
        current = self.data.hints_used.get(challenge_id, 0)
        self.data.hints_used[challenge_id] = current + 1
        self.save()

    def is_completed(self, challenge_id: str) -> bool:
        return self.data.completed.get(challenge_id, False)

    @property
    def completed_count(self) -> int:
        return sum(1 for v in self.data.completed.values() if v)

    def get_attempts_for(self, challenge_id: str) -> list[dict]:
        return [a for a in self.data.attempts if a["challenge_id"] == challenge_id]

    def get_stats(self) -> dict:
        """取得整體統計資料。"""
        total_attempts = len(self.data.attempts)
        successful = sum(1 for a in self.data.attempts if a["passed"])
        return {
            "completed": self.completed_count,
            "total_attempts": total_attempts,
            "success_rate": (successful / total_attempts * 100) if total_attempts > 0 else 0,
            "hints_used": sum(self.data.hints_used.values()),
        }

    def reset(self) -> None:
        """重設所有進度。"""
        self.data = ProgressData()
        self.save()
