"""Random generation utilities (password, UUID, string)."""

import secrets
import string
import uuid
import click
from ..utils import echo_result, error


@click.group(name="gen", help="Random generation tools.")
def gen_group():
    """Generation tool group."""
    pass


@gen_group.command(name="password", help="Generate a random password.")
@click.option("--length", "-l", default=16, help="Password length (default: 16).")
@click.option("--no-symbols", is_flag=True, help="Exclude symbols, only letters and digits.")
def gen_password(length: int, no_symbols: bool):
    """Generate a cryptographically strong random password."""
    if length < 4:
        error("Password length must be at least 4.")

    if no_symbols:
        alphabet = string.ascii_letters + string.digits
    else:
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{}|;:,.<>?"

    pwd = "".join(secrets.choice(alphabet) for _ in range(length))
    echo_result(pwd)


@gen_group.command(name="uuid", help="Generate a random UUID (v4).")
def gen_uuid():
    """Generate a UUID v4."""
    echo_result(str(uuid.uuid4()))


@gen_group.command(name="string", help="Generate a random string.")
@click.option("--length", "-l", default=16, help="String length (default: 16).")
@click.option(
    "--charset", "-c",
    type=click.Choice(["hex", "alpha", "alphanumeric", "lower", "upper"]),
    default="alphanumeric",
    help="Character set to use.",
)
def gen_string(length: int, charset: str):
    """Generate a random string from a specified character set."""
    if length < 1:
        error("String length must be at least 1.")

    charsets = {
        "hex": string.hexdigits.lower()[:-2],  # "0123456789abcdef"
        "alpha": string.ascii_letters,
        "alphanumeric": string.ascii_letters + string.digits,
        "lower": string.ascii_lowercase,
        "upper": string.ascii_uppercase,
    }

    alphabet = charsets[charset]
    result = "".join(secrets.choice(alphabet) for _ in range(length))
    echo_result(result)
