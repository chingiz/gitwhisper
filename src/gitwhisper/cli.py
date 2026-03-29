import typer

from gitwhisper.git import get_staged_diff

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
    typer.echo(diff)
