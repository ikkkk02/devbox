"""Shared utility functions for devbox."""

import click


def success(msg: str) -> None:
    """Print a success-style message."""
    click.echo(msg)


def error(msg: str) -> None:
    """Print an error-style message and exit."""
    raise click.ClickException(msg)


def echo_result(value: str) -> None:
    """Print the result value cleanly."""
    click.echo(value)
