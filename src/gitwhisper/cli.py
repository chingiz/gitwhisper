from __future__ import annotations

import re
import subprocess

import httpx
import typer
from rich.console import Console

from gitwhisper.config import ConfigError, load_config
from gitwhisper.git import get_staged_diff, run_commit
from gitwhisper.llm import generate_commit_message

app = typer.Typer(help="GitWhisper — AI-powered Conventional Commit messages")
console = Console()

TYPE_COLORS = {
    "feat": "green",
    "fix": "red",
    "docs": "blue",
    "style": "magenta",
    "refactor": "yellow",
    "perf": "cyan",
    "test": "bright_yellow",
    "build": "dim",
    "ci": "dim",
    "chore": "dim",
}


def colorize_message(message: str) -> str:
    match = re.match(r"^(\w+)(.*)$", message)
    if match:
        commit_type = match.group(1)
        rest = match.group(2)
        color = TYPE_COLORS.get(commit_type, "white")
        return f"[{color}]{commit_type}[/{color}]{rest}"
    return message


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    if ctx.invoked_subcommand is None:
        typer.echo(ctx.get_help())


@app.command()
def commit():
    """Generate a commit message from staged changes."""
    diff = get_staged_diff()
    if diff is None:
        typer.echo("No staged changes found. Stage changes with `git add` first.")
        raise typer.Exit(code=1)

    try:
        config = load_config()
    except ConfigError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(code=1)

    try:
        with console.status("Generating commit message..."):
            message = generate_commit_message(diff, config)
    except httpx.HTTPStatusError as e:
        typer.echo(f"LLM API error: {e.response.status_code} {e.response.text}", err=True)
        raise typer.Exit(code=1)

    console.print(f"\n{colorize_message(message)}\n")

    while True:
        choice = typer.prompt("[y]es / [n]o / [e]dit").strip().lower()
        if choice in ("y", "yes"):
            try:
                run_commit(message)
            except subprocess.CalledProcessError as e:
                typer.echo(f"Git commit failed: {e}", err=True)
                raise typer.Exit(code=1)
            typer.echo("Committed!")
            return
        elif choice in ("n", "no"):
            typer.echo("Commit cancelled.")
            return
        elif choice in ("e", "edit"):
            message = typer.prompt("Edit message", default=message)
            try:
                run_commit(message)
            except subprocess.CalledProcessError as e:
                typer.echo(f"Git commit failed: {e}", err=True)
                raise typer.Exit(code=1)
            typer.echo("Committed!")
            return
