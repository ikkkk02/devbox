"""DevBox CLI — main entry point."""

import click
from .commands.timestamp import ts_group
from .commands.encode import enc_group
from .commands.format import fmt_group
from .commands.hash import hash_group
from .commands.stat import stat_group
from .commands.generate import gen_group


@click.group(help="DevBox — A lightweight CLI developer toolbox.")
@click.version_option(version="1.0.0", prog_name="devbox")
def main():
    """DevBox main CLI."""
    pass


main.add_command(ts_group)
main.add_command(enc_group)
main.add_command(fmt_group)
main.add_command(hash_group)
main.add_command(stat_group)
main.add_command(gen_group)
