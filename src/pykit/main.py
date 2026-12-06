from pathlib import Path
from typing import Annotated

import pyfiglet
import questionary
from questionary import Style
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from typer import Argument, Context, Exit, Option, Typer, colors, secho

from pykit.hashing import hash_file

custom_style = Style(
    [
        ("qmark", "fg:#a855f7 bold"),  # The '?' symbol
        # The question text ("What would you like to do?")
        ("question", "bold"),
        ("pointer", "fg:#a855f7 bold"),  # The '»' selection arrow
        ("highlighted", "fg:#a855f7 bold"),  # The currently hovered option
        ("selected", "fg:#22c55e"),  # Selected item (for checkboxes)
        # The final chosen answer shown after pressing Enter
        ("answer", "fg:#38bdf8 bold"),
        ("separator", "fg:#6b7280"),  # Divider line (questionary.Separator())
    ]
)

app = Typer(add_completion=False)
console = Console()


def show_banner() -> None:
    console.clear()
    ascii_art = pyfiglet.figlet_format("PYKIT", font="ansi_shadow")
    console.print(Text(ascii_art, style="bold medium_purple1"), end="")

    console.print("Python Security Toolkit & Criptographic Auditor", style="dim white")
    console.print("Command-Line Security Utilities v1.0\n", style="dim white")

    console.print(
        Panel(
            "Yaroo Security Tools (c) 2026 ",
            box=box.SQUARE,
            border_style="medium_purple1",
            expand=False,
        )
    )


def interactive_menu() -> None:
    show_banner()
    choice = questionary.select(
        "What would you like to do?",
        choices=[
            questionary.Choice("Hash a file (SHA-256 / BLAKE2b / MD5)", value="hash"),
            questionary.Choice("Verify a file cheksum(--check)", value="check"),
            questionary.Separator(),
            questionary.Choice("Exit", value="exit"),
        ],
        style=custom_style,
    ).ask()

    if choice == "hash":
        algo_type = questionary.select(
            "Select algorithm",
            choices=[
                questionary.Choice("SHA-256", value="sha256"),
                questionary.Choice("BLAKE2b", value="blake2b"),
                questionary.Choice("MD5", value="md5"),
                questionary.Separator(),
            ],
            style=custom_style,
        ).ask()

        while True:
            file_path = questionary.path("Enter path to file").ask()

            if file_path is None:
                return

            if file_path.strip():
                break
            console.print("Please enter a file path.")

        digest = hash_file(file_path, algo_type)
        console.print(f"\n[bold cyan][{algo_type.upper()}][/bold cyan] {digest}\n")

    elif choice == "check":
        while True:
            file_path = questionary.path("Enter path to file:").ask()
            expected = questionary.text("Enter expected hash:").ask()

            if file_path is None or expected is None:
                return

            if file_path.strip() and expected.strip():
                break

            console.print("Please enter a file path.")

        algo_used = questionary.select(
            "Select algorithm used for the provided Hash",
            choices=[
                questionary.Choice("SHA-256", value="sha256"),
                questionary.Choice("BLAKE2b", value="blake2b"),
                questionary.Choice("MD5", value="md5"),
                questionary.Separator(),
            ],
            style=custom_style,
        ).ask()
        if file_path and expected:
            actual = hash_file(file_path, algo_used)
            if actual.casefold() == expected.strip().casefold():
                console.print("\n[bold green]✔ Match! File is verified.[/bold green]\n")
            else:
                console.print(
                    "\n[bold red]✘ Mismatch! Hashes do not match.[/bold red]\n"
                )

    elif choice == "exit" or choice is None:
        raise Exit()


@app.callback(invoke_without_command=True)
def callback(ctx: Context) -> None:
    """PyKit: Security utilities CLI."""
    # Launch the visual menu if user types just `pykit` with no subcommand
    if ctx.invoked_subcommand is None:
        interactive_menu()


@app.command()
def hash(
    file: Annotated[Path, Argument(help="Path to the file to hash")],
    check: Annotated[
        bool,
        Option("--check", "-c", help="Prompt for an expected hash to verify against"),
    ] = False,
    algorithm: Annotated[
        str,
        Option(
            "--algorithm",
            "-a",
            help="Hash algorithm (sha256, sha512, blake2b, md5)",
        ),
    ] = "sha256",
) -> None:
    """Generate a cryptographic hash for the given file."""
    try:
        digest = hash_file(file, algorithm)

        if check:
            expected = questionary.text("Enter expected hash:").ask()
            if expected is None or not expected.strip():
                secho("No expected hash provided.", fg=colors.RED, err=True)
                raise Exit(code=1)

            if digest.casefold() == expected.strip().casefold():
                secho("✔ Match! File is verified.", fg=colors.GREEN)
            else:
                secho("✘ Mismatch! Hashes do not match.", fg=colors.YELLOW, err=True)
                raise Exit(code=1)
        else:
            secho(
                f"[{algorithm.upper()}]  ({file.name})  {digest}",
                fg=colors.BRIGHT_GREEN,
                bold=True,
            )

    except (OSError, ValueError) as error:
        secho(f"Error: {error}", fg=colors.RED, err=True)
        raise Exit(code=1)


def main():
    app()


if __name__ == "__main__":
    main()
