"""Timestamp conversion utilities."""

import click
from datetime import datetime, timezone
from ..utils import echo_result, error


@click.group(name="ts", help="Timestamp conversion tools.")
def ts_group():
    """Timestamp tool group."""
    pass


@ts_group.command(name="now", help="Output the current Unix timestamp (seconds).")
@click.option("--ms", is_flag=True, help="Output in milliseconds.")
def ts_now(ms: bool):
    """Print current Unix timestamp."""
    now = datetime.now(timezone.utc)
    ts = int(now.timestamp())
    if ms:
        ts = int(now.timestamp() * 1000)
    echo_result(str(ts))


@ts_group.command(name="to-time", help="Convert a Unix timestamp to human-readable time.")
@click.argument("timestamp", type=int)
@click.option("--ms", is_flag=True, help="Input is in milliseconds.")
@click.option("--utc", is_flag=True, help="Output in UTC instead of local time.")
def ts_to_time(timestamp: int, ms: bool, utc: bool):
    """Convert timestamp to readable datetime string."""
    try:
        if ms:
            timestamp = timestamp / 1000.0
        if utc:
            dt = datetime.fromtimestamp(timestamp, tz=timezone.utc)
            result = dt.strftime("%Y-%m-%d %H:%M:%S UTC")
        else:
            dt = datetime.fromtimestamp(timestamp)
            result = dt.strftime("%Y-%m-%d %H:%M:%S")
        echo_result(result)
    except (ValueError, OSError) as e:
        error(f"Invalid timestamp: {e}")


@ts_group.command(name="to-ts", help="Convert a human-readable time to Unix timestamp.")
@click.argument("time_str")
@click.option("--ms", is_flag=True, help="Output in milliseconds.")
@click.option("--utc", is_flag=True, help="Interpret input as UTC.")
def ts_to_ts(time_str: str, ms: bool, utc: bool):
    """Convert human-readable time string to Unix timestamp."""
    formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d",
        "%Y/%m/%d %H:%M:%S",
        "%Y/%m/%d",
    ]
    for fmt in formats:
        try:
            if utc:
                dt = datetime.strptime(time_str, fmt).replace(tzinfo=timezone.utc)
            else:
                dt = datetime.strptime(time_str, fmt)
            ts = int(dt.timestamp())
            if ms:
                ts = int(dt.timestamp() * 1000)
            echo_result(str(ts))
            return
        except ValueError:
            continue
    error(
        f"Cannot parse time string: '{time_str}'. "
        f"Supported formats: YYYY-MM-DD HH:MM:SS, YYYY-MM-DDTHH:MM:SS, YYYY-MM-DD, "
        f"YYYY/MM/DD HH:MM:SS, YYYY/MM/DD"
    )
