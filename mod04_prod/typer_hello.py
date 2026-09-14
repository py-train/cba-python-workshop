"""
Typer hello world — warm up before extending cli.py in the Incident Analyzer.

Typer builds CLIs from type-annotated functions.
Arguments are positional; Options use --name syntax.
To run: python typer_hello.py --help
"""
import typer

app = typer.Typer(help="Hello CLI")


# TODO: implement a 'greet' command that takes:
#   - name: str  (positional Argument)
#   - loud: bool (--loud flag, default False)
# If loud is True, print the greeting in UPPERCASE.
# Usage: python typer_hello.py greet Alice --loud
#   -> HELLO, ALICE!


# TODO: implement a 'count' command that takes:
#   - limit: int (--limit Option, default 5)
# Print numbers 1 through limit, space-separated.
# Usage: python typer_hello.py count --limit 3
#   -> 1 2 3


if __name__ == "__main__":
    app()
