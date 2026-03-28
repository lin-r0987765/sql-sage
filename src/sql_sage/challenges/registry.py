"""挑戰關卡的核心定義與註冊機制。"""

from __future__ import annotations

import enum
from dataclasses import dataclass, field
from typing import Callable, Optional


class Difficulty(enum.Enum):
    """難度等級。"""
    BEGINNER = "入門"
    EASY = "初級"
    MEDIUM = "中級"
    HARD = "進階"
    EXPERT = "大師"

    def __str__(self) -> str:
        return self.value

    @property
    def stars(self) -> str:
        mapping = {
            Difficulty.BEGINNER: "⭐",
            Difficulty.EASY: "⭐⭐",
            Difficulty.MEDIUM: "⭐⭐⭐",
            Difficulty.HARD: "⭐⭐⭐⭐",
            Difficulty.EXPERT: "⭐⭐⭐⭐⭐",
        }
        return mapping[self]


@dataclass
class Challenge:
    """一道 SQL 挑戰題。"""
    id: str
    title: str
    description: str
    dataset: str  # 對應 datasets 裡的 key
    difficulty: Difficulty
    hints: list[str] = field(default_factory=list)
    expected_sql: Optional[str] = None  # 參考答案
    validator: Optional[Callable] = None  # 自訂驗證函式
    tags: list[str] = field(default_factory=list)
    concepts: list[str] = field(default_factory=list)  # 教學概念

    def get_hint(self, index: int) -> Optional[str]:
        """取得第 N 個提示（從 0 開始）。"""
        if 0 <= index < len(self.hints):
            return self.hints[index]
        return None


class ChallengeRegistry:
    """管理所有挑戰關卡。"""

    def __init__(self):
        self._challenges: dict[str, Challenge] = {}
        self._order: list[str] = []

    def register(self, challenge: Challenge) -> None:
        """註冊一道挑戰題。"""
        self._challenges[challenge.id] = challenge
        if challenge.id not in self._order:
            self._order.append(challenge.id)

    def get(self, challenge_id: str) -> Optional[Challenge]:
        return self._challenges.get(challenge_id)

    def list_all(self) -> list[Challenge]:
        return [self._challenges[cid] for cid in self._order if cid in self._challenges]

    def list_by_difficulty(self, difficulty: Difficulty) -> list[Challenge]:
        return [c for c in self.list_all() if c.difficulty == difficulty]

    def list_by_dataset(self, dataset: str) -> list[Challenge]:
        return [c for c in self.list_all() if c.dataset == dataset]

    def list_by_tag(self, tag: str) -> list[Challenge]:
        return [c for c in self.list_all() if tag in c.tags]

    @property
    def count(self) -> int:
        return len(self._challenges)
