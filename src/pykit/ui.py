import pyfiglet
from questionary import Style
from rich import box
from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

console = Console()

custom_style = Style(
    [
        ("qmark", "fg:#a855f7 bold"),
        ("question", "bold"),
        ("pointer", "fg:#a855f7 bold"),
        ("highlighted", "fg:#a855f7 bold"),
        ("selected", "fg:#22c55e"),
        ("answer", "fg:#38bdf8 bold"),
        ("separator", "fg:#6b7280"),
    ]
)


def show_banner() -> None:
    console.clear()
    console.print("\n" * 6)
    raw_art = pyfiglet.figlet_format("PYKIT", font="ansi_shadow")
    clean_art = "\n".join(
        line.rstrip() for line in raw_art.splitlines() if line.strip()
    )

    console.print(Align.left(Text(clean_art, style="bold medium_purple1")))
    console.print(
        Align.left(
            Text("Python Security Toolkit & Cryptographic Auditor", style="dim white")
        )
    )
    console.print(
        Align.left(Text("Command-Line Security Utilities v1.0\n", style="dim white"))
    )
    console.print(
        Align.left(
            Panel(
                "Yaroo Security Tools (c) 2026",
                box=box.SQUARE,
                border_style="medium_purple1",
                expand=False,
            )
        )
    )
    console.print()


def display_password_report(result: dict) -> None:
    """Render a styled Rich table for the password analysis dictionary."""

    rating = result.get("rating", "Unknown")
    rating_color = {
        "Strong": "bold green",
        "Medium": "bold yellow",
        "Weak": "bold red",
    }.get(rating, "bold cyan")

    table = Table(
        title="Password Security Audit",
        box=box.ROUNDED,
        border_style="medium_purple1",
        header_style="bold medium_purple1",
    )

    table.add_column("Security checks", style="white", no_wrap=True)
    table.add_column("Status", style="white", no_wrap=True, justify="center")
    table.add_column("Details", style="dim white")

    checks = result.get("checks", {})
    for check_name, passed in checks.items():
        label = check_name.replace("_", " ").title()
        status = (
            "[bold green]✔ Pass[/bold green]"
            if passed
            else "[bold red]✘ Fail[/bold red]"
        )
        detail = "Meets requirement" if passed else "Pattern/rule violated"
        table.add_row(label, status, detail)

    table.add_section()
    table.add_row(
        "[bold]Overall Strength[/bold]",
        f"[{rating_color}]{rating}[/{rating_color}]",
        f"Score: {result.get('score', 0)}/100",
    )

    console.print()

    console.print(table)
    console.print()
