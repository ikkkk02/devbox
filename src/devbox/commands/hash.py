"""Hash calculation utilities (MD5, SHA1, SHA256)."""

import hashlib
import click
from pathlib import Path
from ..utils import echo_result, error


@click.group(name="hash", help="Hash calculation tools.")
def hash_group():
    """Hash tool group."""
    pass


def _compute_hash(algo: str, data: bytes) -> str:
    """Compute hash of data using the given algorithm name."""
    h = hashlib.new(algo)
    h.update(data)
    return h.hexdigest()


def _hash_input(algo: str, input_str: str, upper: bool) -> None:
    """Hash either a string or a file path."""
    path = Path(input_str)
    if path.exists() and path.is_file():
        try:
            data = path.read_bytes()
        except Exception as e:
            error(f"Cannot read file: {e}")
    else:
        data = input_str.encode("utf-8")

    result = _compute_hash(algo, data)
    if upper:
        result = result.upper()
    echo_result(result)


@hash_group.command(name="md5", help="Compute MD5 hash.")
@click.argument("input")
@click.option("--upper", "-u", is_flag=True, help="Output uppercase hex.")
def hash_md5(input: str, upper: bool):
    """Compute MD5 hash of a string or file."""
    _hash_input("md5", input, upper)


@hash_group.command(name="sha1", help="Compute SHA1 hash.")
@click.argument("input")
@click.option("--upper", "-u", is_flag=True, help="Output uppercase hex.")
def hash_sha1(input: str, upper: bool):
    """Compute SHA1 hash of a string or file."""
    _hash_input("sha1", input, upper)


@hash_group.command(name="sha256", help="Compute SHA256 hash.")
@click.argument("input")
@click.option("--upper", "-u", is_flag=True, help="Output uppercase hex.")
def hash_sha256(input: str, upper: bool):
    """Compute SHA256 hash of a string or file."""
    _hash_input("sha256", input, upper)
