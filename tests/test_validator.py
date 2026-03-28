"""驗證器測試。"""

import pytest
from sql_sage.engine import SQLEngine
from sql_sage.challenges.registry import Challenge, Difficulty
from sql_sage.validator import validate_query, normalize_rows


class TestNormalizeRows:
    def test_basic(self):
        rows = [(1, "Hello"), (2, "World")]
        result = normalize_rows(rows)
        assert result == {("1", "hello"), ("2", "world")}

    def test_strips_whitespace(self):
        rows = [(" a ", " B ")]
        result = normalize_rows(rows)
        assert result == {("a", "b")}


class TestValidateQuery:
    def setup_method(self):
        self.engine = SQLEngine()
        self.engine.execute_script("""
            CREATE TABLE items (id INTEGER, name TEXT, price REAL);
            INSERT INTO items VALUES (1, 'Apple', 30);
            INSERT INTO items VALUES (2, 'Banana', 20);
            INSERT INTO items VALUES (3, 'Cherry', 50);
        """)

    def teardown_method(self):
        self.engine.close()

    def test_correct_answer(self):
        challenge = Challenge(
            id="t-01", title="T", description="", dataset="test",
            difficulty=Difficulty.BEGINNER,
            expected_sql="SELECT name, price FROM items WHERE price > 25",
        )
        result = validate_query(
            self.engine, challenge,
            "SELECT name, price FROM items WHERE price > 25",
        )
        assert result.passed

    def test_wrong_answer(self):
        challenge = Challenge(
            id="t-01", title="T", description="", dataset="test",
            difficulty=Difficulty.BEGINNER,
            expected_sql="SELECT name FROM items WHERE price > 25",
        )
        result = validate_query(
            self.engine, challenge,
            "SELECT name FROM items WHERE price < 25",
        )
        assert not result.passed

    def test_sql_error(self):
        challenge = Challenge(
            id="t-01", title="T", description="", dataset="test",
            difficulty=Difficulty.BEGINNER,
            expected_sql="SELECT * FROM items",
        )
        result = validate_query(
            self.engine, challenge,
            "SELEC * FORM items",  # 故意打錯
        )
        assert not result.passed
        assert "錯誤" in result.message

    def test_order_independent(self):
        """不同 ORDER BY 但結果集相同應視為正確。"""
        challenge = Challenge(
            id="t-01", title="T", description="", dataset="test",
            difficulty=Difficulty.BEGINNER,
            expected_sql="SELECT name FROM items ORDER BY name ASC",
        )
        result = validate_query(
            self.engine, challenge,
            "SELECT name FROM items ORDER BY name DESC",
        )
        assert result.passed  # 無序比對

    def test_custom_validator(self):
        challenge = Challenge(
            id="t-01", title="T", description="", dataset="test",
            difficulty=Difficulty.BEGINNER,
            validator=lambda r: r.row_count == 3,
        )
        result = validate_query(
            self.engine, challenge,
            "SELECT * FROM items",
        )
        assert result.passed
