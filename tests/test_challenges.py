"""挑戰關卡系統測試。"""

import pytest
from sql_sage.challenges.registry import Challenge, ChallengeRegistry, Difficulty


class TestDifficulty:
    def test_stars(self):
        assert Difficulty.BEGINNER.stars == "⭐"
        assert Difficulty.EXPERT.stars == "⭐⭐⭐⭐⭐"

    def test_str(self):
        assert str(Difficulty.MEDIUM) == "中級"


class TestChallenge:
    def test_get_hint(self):
        c = Challenge(
            id="test-01",
            title="測試",
            description="測試描述",
            dataset="test",
            difficulty=Difficulty.BEGINNER,
            hints=["提示一", "提示二"],
        )
        assert c.get_hint(0) == "提示一"
        assert c.get_hint(1) == "提示二"
        assert c.get_hint(2) is None
        assert c.get_hint(-1) is None


class TestChallengeRegistry:
    def setup_method(self):
        self.registry = ChallengeRegistry()
        self.c1 = Challenge(
            id="a-01", title="A", description="", dataset="ds1",
            difficulty=Difficulty.BEGINNER, tags=["SELECT"],
        )
        self.c2 = Challenge(
            id="a-02", title="B", description="", dataset="ds1",
            difficulty=Difficulty.MEDIUM, tags=["JOIN"],
        )
        self.c3 = Challenge(
            id="b-01", title="C", description="", dataset="ds2",
            difficulty=Difficulty.MEDIUM, tags=["SELECT", "JOIN"],
        )
        self.registry.register(self.c1)
        self.registry.register(self.c2)
        self.registry.register(self.c3)

    def test_count(self):
        assert self.registry.count == 3

    def test_get(self):
        assert self.registry.get("a-01") == self.c1
        assert self.registry.get("nonexistent") is None

    def test_list_all(self):
        all_c = self.registry.list_all()
        assert len(all_c) == 3
        assert all_c[0].id == "a-01"

    def test_list_by_difficulty(self):
        medium = self.registry.list_by_difficulty(Difficulty.MEDIUM)
        assert len(medium) == 2

    def test_list_by_dataset(self):
        ds1 = self.registry.list_by_dataset("ds1")
        assert len(ds1) == 2

    def test_list_by_tag(self):
        select = self.registry.list_by_tag("SELECT")
        assert len(select) == 2
        join = self.registry.list_by_tag("JOIN")
        assert len(join) == 2
