"""終端機渲染器：使用 Rich 呈現漂亮的輸出。"""

from __future__ import annotations

from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.markdown import Markdown
from rich import box

from sql_sage.engine import QueryResult
from sql_sage.challenges.registry import Challenge, Difficulty


console = Console()


def render_welcome() -> None:
    """渲染歡迎畫面。"""
    banner = r"""
   ___  ___  _       ___
  / __\/ _ \| |     / __\ __ _  __ _  ___
  \__ \ | | | |     \__ \/ _` |/ _` |/ _ \
  ___) | |_| | |___ ___) | (_| | (_| |  __/
 |____/ \__\_\_____|____/ \__,_|\__, |\___|
                                |___/
    """
    console.print(
        Panel(
            Text(banner, style="bold cyan")
            + Text("\n  互動式 SQL 學習環境 —— 在終端機中練功，從菜鳥變大師\n", style="italic"),
            border_style="cyan",
            box=box.DOUBLE,
        )
    )


def render_challenge(challenge: Challenge, completed: bool = False) -> None:
    """渲染一道挑戰題。"""
    status = "✅ 已完成" if completed else "🔲 未完成"
    title = f"{challenge.title}  [{status}]"
    body = (
        f"[bold]{challenge.description}[/bold]\n\n"
        f"難度：{challenge.difficulty.stars} {challenge.difficulty}\n"
        f"概念：{', '.join(challenge.concepts)}\n"
        f"提示：共 {len(challenge.hints)} 個（輸入 hint 查看）"
    )
    console.print(Panel(body, title=title, border_style="yellow", box=box.ROUNDED))


def render_query_result(result: QueryResult) -> None:
    """渲染查詢結果為表格。"""
    if not result.success:
        console.print(f"[red]❌ 錯誤：{result.error}[/red]")
        return

    if not result.columns:
        console.print(f"[dim]（無回傳資料，影響 {result.row_count} 筆）[/dim]")
        return

    table = Table(box=box.SIMPLE_HEAVY, show_lines=True, border_style="blue")
    for col in result.columns:
        table.add_column(col, style="cyan", header_style="bold cyan")

    for row in result.rows:
        table.add_row(*[str(v) for v in row])

    console.print(table)
    console.print(f"[dim]共 {result.row_count} 筆結果[/dim]")


def render_challenge_list(
    challenges: list[Challenge],
    completed_ids: set[str],
) -> None:
    """渲染挑戰列表。"""
    table = Table(
        title="📋 挑戰列表",
        box=box.ROUNDED,
        border_style="green",
        show_lines=True,
    )
    table.add_column("ID", style="bold", width=8)
    table.add_column("標題", style="cyan", width=20)
    table.add_column("難度", width=16)
    table.add_column("資料集", width=14)
    table.add_column("狀態", width=10)

    for c in challenges:
        status = "✅" if c.id in completed_ids else "🔲"
        table.add_row(c.id, c.title, f"{c.difficulty.stars}", c.dataset, status)

    console.print(table)


def render_hint(hint: str, index: int, total: int) -> None:
    """渲染提示。"""
    console.print(
        Panel(
            f"[yellow]{hint}[/yellow]",
            title=f"💡 提示 {index + 1}/{total}",
            border_style="yellow",
            box=box.ROUNDED,
        )
    )


def render_stats(stats: dict, total_challenges: int) -> None:
    """渲染學習統計。"""
    body = (
        f"🏆 已完成關卡：{stats['completed']}/{total_challenges}\n"
        f"📝 總嘗試次數：{stats['total_attempts']}\n"
        f"🎯 成功率：{stats['success_rate']:.1f}%\n"
        f"💡 使用提示：{stats['hints_used']} 次"
    )
    console.print(Panel(body, title="📊 學習統計", border_style="magenta", box=box.ROUNDED))


def render_schema(schema_sql: str, dataset_name: str) -> None:
    """渲染資料庫架構。"""
    console.print(
        Panel(
            f"[green]{schema_sql}[/green]",
            title=f"🗄️ {dataset_name} 資料庫架構",
            border_style="green",
            box=box.ROUNDED,
        )
    )


def render_help() -> None:
    """渲染指令說明。"""
    help_text = """
[bold cyan]可用指令：[/bold cyan]

  [bold]list[/bold]          列出所有挑戰關卡
  [bold]play <id>[/bold]     開始挑戰指定關卡（如 play bs-01）
  [bold]schema[/bold]        查看目前資料集的表結構
  [bold]hint[/bold]          查看目前關卡的下一個提示
  [bold]answer[/bold]        查看目前關卡的參考答案
  [bold]skip[/bold]          跳過目前關卡
  [bold]stats[/bold]         查看學習統計
  [bold]reset[/bold]         重設所有進度
  [bold]sandbox[/bold]       進入自由練習模式（可自由執行 SQL）
  [bold]help[/bold]          顯示此說明
  [bold]quit[/bold]          離開 SQL Sage

[dim]在挑戰模式中，直接輸入 SQL 語句即可提交答案。[/dim]
"""
    console.print(Panel(help_text, title="❓ 指令說明", border_style="blue", box=box.ROUNDED))


def render_success(message: str) -> None:
    console.print(f"[bold green]{message}[/bold green]")


def render_error(message: str) -> None:
    console.print(f"[bold red]{message}[/bold red]")


def render_info(message: str) -> None:
    console.print(f"[bold blue]{message}[/bold blue]")
