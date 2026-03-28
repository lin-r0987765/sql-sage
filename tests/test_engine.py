"""SQLEngine 單元測試。"""

import pytest
from sql_sage.engine import SQLEngine, QueryResult


class TestQueryResult:
    def test_success_result(self):
        r = QueryResult(columns=["id", "name"], rows=[(1, "test")], row_count=1)
        assert r.success is True
        assert r.error is None

    def test_error_result(self):
        r = QueryResult(columns=[], rows=[], row_count=0, error="syntax error")
        assert r.success is False
        assert r.error == "syntax error"

    def test_to_dicts(self):
        r = QueryResult(
            columns=["id", "name"],
            rows=[(1, "Alice"), (2, "Bob")],
            row_count=2,
        )
        dicts = r.to_dicts()
        assert dicts == [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]


class TestSQLEngine:
    def setup_method(self):
        self.engine = SQLEngine()

    def teardown_method(self):
        self.engine.close()

    def test_create_and_query(self):
        self.engine.execute("CREATE TABLE test (id INTEGER, value TEXT)")
        self.engine.execute("INSERT INTO test VALUES (1, 'hello')")
        result = self.engine.execute("SELECT * FROM test")
        assert result.success
        assert result.rows == [(1, "hello")]
        assert result.columns == ["id", "value"]

    def test_execute_script(self):
        script = """
        CREATE TABLE items (id INTEGER, name TEXT);
        INSERT INTO items VALUES (1, 'apple');
        INSERT INTO items VALUES (2, 'banana');
        """
        self.engine.execute_script(script)
        result = self.engine.execute("SELECT COUNT(*) FROM items")
        assert result.rows == [(2,)]

    def test_error_handling(self):
        result = self.engine.execute("SELECT * FROM nonexistent")
        assert not result.success
        assert result.error is not None

    def test_reset(self):
        self.engine.execute("CREATE TABLE t (id INTEGER)")
        self.engine.reset()
        result = self.engine.execute("SELECT * FROM t")
        assert not result.success  # 表已被清除

    def test_foreign_keys_enabled(self):
        result = self.engine.execute("PRAGMA foreign_keys")
        assert result.rows == [(1,)]
