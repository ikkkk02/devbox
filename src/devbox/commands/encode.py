"""Encoding/decoding utilities (Base64, URL)."""

import click
from base64 import b64encode, b64decode
from urllib.parse import quote, unquote
from ..utils import echo_result, error


@click.group(name="enc", help="Encoding / decoding tools.")
def enc_group():
    """Encoding tool group."""
    pass


@enc_group.command(name="b64", help="Base64 encode or decode a string.")
@click.argument("text")
@click.option("--decode", "-d", is_flag=True, help="Decode instead of encode.")
def enc_b64(text: str, decode: bool):
    """Base64 encode or decode."""
    try:
        if decode:
            result = b64decode(text.encode("utf-8")).decode("utf-8")
        else:
            result = b64encode(text.encode("utf-8")).decode("utf-8")
        echo_result(result)
    except Exception as e:
        error(f"Base64 operation failed: {e}")


@enc_group.command(name="url", help="URL encode or decode a string.")
@click.argument("text")
@click.option("--decode", "-d", is_flag=True, help="Decode instead of encode.")
def enc_url(text: str, decode: bool):
    """URL encode or decode."""
    try:
        if decode:
            result = unquote(text)
        else:
            result = quote(text, safe="")
        echo_result(result)
    except Exception as e:
        error(f"URL operation failed: {e}")
