"""Text file / stdin statistics."""

import sys
import click
from pathlib import Path
from ..utils import echo_result, error


@click.group(name="stat", help="Text statistics tools.")
def stat_group():
    """Statistics tool group."""
    pass


@stat_group.command(name="file", help="Count lines, words, chars, and file size.")
@click.argument("path", required=False)
@click.option("--lines", "-l", "show_lines", is_flag=True, help="Show line count only.")
@click.option("--bytes", "-b", "show_bytes", is_flag=True, help="Show byte count only.")
def stat_file(path: str | None, show_lines: bool, show_bytes: bool):
    """Display statistics for a file or stdin."""
    # Determine source
    if path:
        p = Path(path)
        if not p.exists():
            error(f"File not found: {path}")
        try:
            content = p.read_text(encoding="utf-8")
            file_size = p.stat().st_size
        except Exception as e:
            error(f"Cannot read file: {e}")
    else:
        if not sys.stdin.isatty():
            content = sys.stdin.read()
            file_size = len(content.encode("utf-8"))
        else:
            error("No file path provided and no input piped.")

    line_count = content.count("\n")
    if content and not content.endswith("\n"):
        line_count += 1
    word_count = len(content.split())
    char_count = len(content)

    if show_lines:
        echo_result(str(line_count))
    elif show_bytes:
        echo_result(str(file_size))
    else:
        echo_result(
            f"  Lines: {line_count}\n"
            f"  Words: {word_count}\n"
            f"  Chars: {char_count}\n"
            f"  Bytes: {file_size}"
        )
