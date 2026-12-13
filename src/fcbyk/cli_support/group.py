"""click 命令组定义。

子命令按需导入（LazyGroup），因此只有真正执行某个子命令时
才会加载它对应的 controller / service（flask、socketio 等）。
"""

import importlib

import click

from fcbyk import commands
from fcbyk.cli_support.callbacks import paths_callback, version_callback
from fcbyk.cli_support.helpers import banner
from fcbyk.cli_support.help import command_label, resolve_alias


class LazyGroup(click.Group):
    """延迟导入子命令模块的命令组"""

    def list_commands(self, ctx):
        return sorted(commands.__all__)

    def get_command(self, ctx, cmd_name):
        cmd_name = resolve_alias(cmd_name)
        command = click.Group.get_command(self, ctx, cmd_name)
        if command is not None:
            return command
        if cmd_name not in commands.__all__:
            return None
        return commands.load_command(cmd_name)

    def format_commands(self, ctx, formatter):
        """命令列表按 “名称, 简写” 的 cargo 风格展示"""
        rows = []
        for name in self.list_commands(ctx):
            command = self.get_command(ctx, name)
            if command is None or command.hidden:
                continue
            rows.append((command_label(name), command))
        if not rows:
            return
        limit = formatter.width - 6 - max(len(label) for label, _ in rows)
        with formatter.section("Commands"):
            formatter.write_dl(
                [(label, command.get_short_help_str(limit)) for label, command in rows]
            )


def help_callback(ctx, param, value):
    """-h/--help 回调：帮助输出末尾保留一个空行"""
    if not value or ctx.resilient_parsing:
        return
    click.echo(ctx.get_help())
    click.echo()
    ctx.exit()


@click.group(
    cls=LazyGroup,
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
def cli(ctx):
    if ctx.invoked_subcommand is None:
        click.secho(banner, fg="white", dim=True)
        click.echo(ctx.get_help())      # 帮助信息
        click.echo()
