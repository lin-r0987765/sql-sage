"""CLI 入口：互動式 SQL 學習主迴圈。"""

from __future__ import annotations

import sys

from prompt_toolkit import PromptSession
from prompt_toolkit.history import InMemoryHistory

from sql_sage.engine import SQLEngine
from sql_sage.challenges.registry import ChallengeRegistry
from sql_sage.challenges.bookstore_challenges import BOOKSTORE_CHALLENGES
from sql_sage.challenges.restaurant_challenges import RESTAURANT_CHALLENGES
from sql_sage.datasets import DATASETS
from sql_sage.progress import ProgressTracker
from sql_sage.validator import validate_query
from sql_sage import renderer


class SQLSageApp:
    """SQL Sage 互動式應用程式。"""

    def __init__(self):
        self.engine = SQLEngine()
        self.registry = ChallengeRegistry()
        self.progress = ProgressTracker()
        self.session = PromptSession(history=InMemoryHistory())
        self.current_challenge = None
        self.current_dataset = None
        self.hint_index = 0

        # 註冊所有挑戰
        for c in BOOKSTORE_CHALLENGES:
            self.registry.register(c)
        for c in RESTAURANT_CHALLENGES:
            self.registry.register(c)

    def _load_dataset(self, dataset_key: str) -> None:
        """載入指定資料集到引擎。"""
        if self.current_dataset == dataset_key:
            return
        ds = DATASETS[dataset_key]
        self.engine.reset()
        self.engine.execute_script(ds["schema"])
        self.engine.execute_script(ds["data"])
        self.current_dataset = dataset_key

    def _completed_ids(self) -> set[str]:
        return {cid for cid, v in self.progress.data.completed.items() if v}

    def cmd_list(self) -> None:
        renderer.render_challenge_list(
            self.registry.list_all(), self._completed_ids()
        )

    def cmd_play(self, challenge_id: str) -> None:
        challenge = self.registry.get(challenge_id)
        if not challenge:
            renderer.render_error(f"找不到關卡 '{challenge_id}'，請用 list 查看所有關卡。")
            return
        self._load_dataset(challenge.dataset)
        self.current_challenge = challenge
        self.hint_index = 0
        renderer.render_challenge(
            challenge, completed=self.progress.is_completed(challenge.id)
        )

    def cmd_schema(self) -> None:
        if not self.current_dataset:
            renderer.render_error("請先用 play <id> 開始一個關卡。")
            return
        ds = DATASETS[self.current_dataset]
        renderer.render_schema(ds["schema"], ds["name"])

    def cmd_hint(self) -> None:
        if not self.current_challenge:
            renderer.render_error("目前沒有進行中的關卡。")
            return
        hint = self.current_challenge.get_hint(self.hint_index)
        if hint is None:
            renderer.render_info("已經沒有更多提示了！")
            return
        renderer.render_hint(
            hint, self.hint_index, len(self.current_challenge.hints)
        )
        self.progress.record_hint(self.current_challenge.id)
        self.hint_index += 1

    def cmd_answer(self) -> None:
        if not self.current_challenge:
            renderer.render_error("目前沒有進行中的關卡。")
            return
        if self.current_challenge.expected_sql:
            renderer.render_info(f"參考答案：\n{self.current_challenge.expected_sql}")
        else:
            renderer.render_info("此關卡沒有參考答案。")

    def cmd_stats(self) -> None:
        stats = self.progress.get_stats()
        renderer.render_stats(stats, self.registry.count)

    def cmd_sandbox(self) -> None:
        """自由練習模式。"""
        renderer.render_info("🏖️ 自由練習模式（輸入 back 返回主選單）")
        if not self.current_dataset:
            # 預設載入書店資料集
            self._load_dataset("bookstore")
            renderer.render_info("已載入「奇幻書店」資料集。")

        while True:
            try:
                sql = self.session.prompt("sandbox> ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not sql:
                continue
            if sql.lower() in ("back", "exit", "quit"):
                break
            result = self.engine.execute(sql)
            renderer.render_query_result(result)

    def cmd_reset(self) -> None:
        self.progress.reset()
        renderer.render_success("✅ 進度已重設！")

    def submit_answer(self, sql: str) -> None:
        """提交 SQL 答案。"""
        if not self.current_challenge:
            # 不在挑戰模式，當作自由查詢
            if self.current_dataset:
                result = self.engine.execute(sql)
                renderer.render_query_result(result)
            else:
                renderer.render_error("請先用 play <id> 開始一個關卡，或用 sandbox 進入自由練習。")
            return

        result = validate_query(self.engine, self.current_challenge, sql)
        self.progress.record_attempt(
            self.current_challenge.id, sql, result.passed
        )

        if result.user_result:
            renderer.render_query_result(result.user_result)

        if result.passed:
            renderer.render_success(result.message)
            renderer.render_info("🎉 輸入 list 選擇下一關，或 skip 繼續。")
        else:
            renderer.render_error(result.message)

    def run(self) -> None:
        """主迴圈。"""
        renderer.render_welcome()
        renderer.render_info("輸入 help 查看所有指令，或 list 開始挑戰！\n")

        while True:
            try:
                prompt_str = "sql-sage> "
                if self.current_challenge:
                    prompt_str = f"[{self.current_challenge.id}]> "
                user_input = self.session.prompt(prompt_str).strip()
            except (EOFError, KeyboardInterrupt):
                renderer.render_info("\n再見！祝學習愉快 🎓")
                break

            if not user_input:
                continue

            parts = user_input.split(maxsplit=1)
            cmd = parts[0].lower()
            arg = parts[1].strip() if len(parts) > 1 else ""

            if cmd in ("quit", "exit", "q"):
                renderer.render_info("再見！祝學習愉快 🎓")
                break
            elif cmd == "list":
                self.cmd_list()
            elif cmd == "play":
                if arg:
                    self.cmd_play(arg)
                else:
                    renderer.render_error("請指定關卡 ID，例如：play bs-01")
            elif cmd == "schema":
                self.cmd_schema()
            elif cmd == "hint":
                self.cmd_hint()
            elif cmd == "answer":
                self.cmd_answer()
            elif cmd == "skip":
                self.current_challenge = None
                self.hint_index = 0
                renderer.render_info("已跳過，輸入 list 選擇其他關卡。")
            elif cmd == "stats":
                self.cmd_stats()
            elif cmd == "sandbox":
                self.cmd_sandbox()
            elif cmd == "reset":
                self.cmd_reset()
            elif cmd == "help":
                renderer.render_help()
            else:
                # 當作 SQL 語句提交
                self.submit_answer(user_input)


def main():
    """CLI 入口點。"""
    app = SQLSageApp()
    app.run()


if __name__ == "__main__":
    main()
