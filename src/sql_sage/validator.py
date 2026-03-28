"""查詢結果驗證器：比對使用者的答案與參考答案。"""

from __future__ import annotations

from sql_sage.engine import SQLEngine, QueryResult
from sql_sage.challenges.registry import Challenge


class ValidationResult:
    """驗證結果。"""

    def __init__(
        self,
        passed: bool,
        message: str,
        user_result: QueryResult | None = None,
        expected_result: QueryResult | None = None,
    ):
        self.passed = passed
        self.message = message
        self.user_result = user_result
        self.expected_result = expected_result


def normalize_rows(rows: list[tuple]) -> set[tuple]:
    """正規化列資料，用於無序比對。"""
    return {tuple(str(v).strip().lower() for v in row) for row in rows}


def validate_query(
    engine: SQLEngine,
    challenge: Challenge,
    user_sql: str,
) -> ValidationResult:
    """驗證使用者的 SQL 查詢。"""
    # 執行使用者的查詢
    user_result = engine.execute(user_sql)
    if not user_result.success:
        return ValidationResult(
            passed=False,
            message=f"❌ SQL 執行錯誤：{user_result.error}",
            user_result=user_result,
        )

    # 如果有自訂驗證函式
    if challenge.validator:
        try:
            is_valid = challenge.validator(user_result)
            if is_valid:
                return ValidationResult(
                    passed=True,
                    message="✅ 太棒了！答案正確！",
                    user_result=user_result,
                )
            else:
                return ValidationResult(
                    passed=False,
                    message="❌ 結果不太對，再想想看？",
                    user_result=user_result,
                )
        except Exception as e:
            return ValidationResult(
                passed=False,
                message=f"❌ 驗證時發生錯誤：{e}",
                user_result=user_result,
            )

    # 使用參考答案比對
    if not challenge.expected_sql:
        return ValidationResult(
            passed=False,
            message="⚠️ 此題尚無參考答案，無法自動驗證。",
            user_result=user_result,
        )

    expected_result = engine.execute(challenge.expected_sql)
    if not expected_result.success:
        return ValidationResult(
            passed=False,
            message=f"⚠️ 參考答案執行錯誤：{expected_result.error}",
            user_result=user_result,
            expected_result=expected_result,
        )

    # 比對欄位數量
    if len(user_result.columns) != len(expected_result.columns):
        return ValidationResult(
            passed=False,
            message=(
                f"❌ 欄位數量不符：你的查詢回傳 {len(user_result.columns)} 個欄位，"
                f"預期 {len(expected_result.columns)} 個欄位。"
            ),
            user_result=user_result,
            expected_result=expected_result,
        )

    # 比對資料列（無序比對）
    user_rows = normalize_rows(user_result.rows)
    expected_rows = normalize_rows(expected_result.rows)

    if user_rows == expected_rows:
        return ValidationResult(
            passed=True,
            message="✅ 太棒了！答案完全正確！",
            user_result=user_result,
            expected_result=expected_result,
        )

    # 部分正確的提示
    if user_rows.issubset(expected_rows):
        missing = len(expected_rows) - len(user_rows)
        return ValidationResult(
            passed=False,
            message=f"🔶 結果部分正確，但少了 {missing} 筆資料。",
            user_result=user_result,
            expected_result=expected_result,
        )

    if expected_rows.issubset(user_rows):
        extra = len(user_rows) - len(expected_rows)
        return ValidationResult(
            passed=False,
            message=f"🔶 包含了正確的資料，但多了 {extra} 筆多餘的資料。",
            user_result=user_result,
            expected_result=expected_result,
        )

    return ValidationResult(
        passed=False,
        message=(
            f"❌ 結果不正確。你的查詢回傳 {len(user_result.rows)} 筆，"
            f"預期 {len(expected_result.rows)} 筆。再試試看！"
        ),
        user_result=user_result,
        expected_result=expected_result,
    )
