"""JSON formatting and validation utilities."""

import json
import sys
import click
from pathlib import Path
from ..utils import echo_result, error


@click.group(name="fmt", help="Formatting tools.")
def fmt_group():
    """Formatting tool group."""
    pass


@fmt_group.command(name="json", help="Pretty-print or validate JSON.")
@click.argument("input", required=False)
@click.option("--indent", "-i", default=2, help="Number of spaces for indentation.")
@click.option("--validate", "-v", is_flag=True, help="Only validate, do not output.")
def fmt_json(input: str | None, indent: int, validate: bool):
    """Pretty-print JSON from argument, file path, or stdin."""
    # Determine source
    raw = None
    if input:
        # Try as file path first, then as literal JSON string
        path = Path(input)
        if path.exists():
            try:
                raw = path.read_text(encoding="utf-8")
            except Exception as e:
                error(f"Cannot read file: {e}")
        else:
            raw = input
    else:
        # Read from stdin
        if not sys.stdin.isatty():
            raw = sys.stdin.read().strip()
        else:
            error("No input provided. Pass a JSON string, file path, or pipe input.")

    if not raw:
        error("Empty input.")

    # Parse and format
    try:
        parsed = json.loads(raw)
        if validate:
            echo_result("Valid JSON")
        else:
            formatted = json.dumps(parsed, indent=indent, ensure_ascii=False)
            echo_result(formatted)
    except json.JSONDecodeError as e:
        error(f"Invalid JSON: {e}")
