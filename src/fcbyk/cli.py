#!/usr/bin/env python3
import click

from fcbyk import commands
from fcbyk.cli_support import (
    version_callback, 
    paths_callback,
    banner
)


def help_callback(ctx, param, value):
    """-h/--help 回调：帮助输出末尾保留一个空行"""
    if not value or ctx.resilient_parsing:
        return
    click.echo(ctx.get_help())
    click.echo()
    ctx.exit()


@click.group(
    invoke_without_command=True,
    add_help_option=False,
)
@click.option(
    '--version', '-v', 
    is_flag=True, 
    callback=version_callback, 
    expose_value=False, 
    is_eager=True, 
    help='Show version and exit.'
)
@click.option(
    '--paths',
    is_flag=True,
    callback=paths_callback,
    expose_value=False,
    is_eager=True,
    help='Show data directory paths.'
)
@click.option(
    '-h', '--help',
    is_flag=True,
    callback=help_callback,
    expose_value=False,
    is_eager=True,
    help='Show this message and exit.'
)
@click.pass_context
def main(ctx):
    if ctx.invoked_subcommand is None:
        click.secho(banner, fg="white", dim=True)
        click.echo(ctx.get_help())      # 帮助信息
        click.echo()


# 注册子命令
for cmd_name in commands.__all__:
    main.add_command(getattr(commands, cmd_name))


if __name__ == "__main__":
    main()
