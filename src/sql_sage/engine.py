"""SQL 執行引擎：封裝 SQLite，提供安全的查詢執行與結果格式化。"""

import sqlite3
from typing import Optional


class QueryResult:
    """查詢結果的封裝。"""

    def __init__(
        self,
        columns: list[str],
        rows: list[tuple],
        row_count: int,
        error: Optional[str] = None,
    ):
        self.columns = columns
        self.rows = rows
        self.row_count = row_count
        self.error = error

    @property
    def success(self) -> bool:
        return self.error is None

    def to_dicts(self) -> list[dict]:
        """將結果轉成 list[dict] 方便比對。"""
        return [dict(zip(self.columns, row)) for row in self.rows]

    def __repr__(self) -> str:
        if self.error:
            return f"QueryResult(error={self.error!r})"
        return f"QueryResult(columns={self.columns}, rows={self.row_count})"


class SQLEngine:
    """基於 SQLite 的記憶體內 SQL 引擎。"""

    def __init__(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("PRAGMA foreign_keys = ON")

    def execute(self, sql: str) -> QueryResult:
        """執行一段 SQL，回傳 QueryResult。"""
        try:
            cursor = self.conn.execute(sql)
            if cursor.description:
                columns = [desc[0] for desc in cursor.description]
                rows = cursor.fetchall()
                return QueryResult(columns=columns, rows=rows, row_count=len(rows))
            else:
                self.conn.commit()
                return QueryResult(
                    columns=[], rows=[], row_count=cursor.rowcount
                )
        except Exception as e:
            return QueryResult(columns=[], rows=[], row_count=0, error=str(e))

    def execute_script(self, script: str) -> None:
        """執行多行 SQL 腳本（用於初始化資料集）。"""
        self.conn.executescript(script)

    def reset(self) -> None:
        """重設引擎（關閉並重新建立連線）。"""
        self.conn.close()
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("PRAGMA foreign_keys = ON")

    def close(self) -> None:
        self.conn.close()
