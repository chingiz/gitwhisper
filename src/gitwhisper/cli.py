import httpx
import typer

from gitwhisper.config import ConfigError, load_config
from gitwhisper.git import get_staged_diff
from gitwhisper.llm import generate_commit_message

app = typer.Typer(help="GitWhisper — AI-powered Conventional Commit messages")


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
        message = generate_commit_message(diff, config)
    except httpx.HTTPStatusError as e:
        typer.echo(f"LLM API error: {e.response.status_code} {e.response.text}", err=True)
        raise typer.Exit(code=1)

    typer.echo(message)
