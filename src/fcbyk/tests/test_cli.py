import os
import subprocess
import sys

import click
import pytest
from click.testing import CliRunner

from fcbyk import commands
from fcbyk.cli_support.group import cli
from fcbyk.cli_support.help import ALIASES, COMMANDS, OPTIONS, command_label, render_help


def test_version_command():
    runner = CliRunner()
    result = runner.invoke(cli, ['--version'])
    assert result.exit_code == 0
    assert 'fcbyk' in result.output
    assert 'Python' in result.output


def test_lansend_command_help():
    runner = CliRunner()
    result = runner.invoke(cli, ['lansend', '--help'])
    assert result.exit_code == 0
    assert 'Start a local web server for sharing files over LAN' in result.output


def test_command_alias_dispatch():
    """简写 ls / ppt 分别等价于 lansend / slide"""
    runner = CliRunner()
    for alias, option in [('ls', '--chat'), ('ppt', '--no-browser')]:
        result = runner.invoke(cli, [alias, '-h'])
        assert result.exit_code == 0
        assert option in result.output


def test_help_spec_matches_click_definitions():
    """help.py 中的命令/选项表必须与真正注册的 click 定义一致"""
    ctx = click.Context(cli, info_name='fcbyk')

    assert sorted(name for name, _ in COMMANDS) == sorted(commands.__all__)

    option_help = {}
    for param in cli.params:
        if isinstance(param, click.Option):
            option_help[frozenset(param.opts)] = param.help

    expected = {}
    for option, text in OPTIONS:
        expected[frozenset(option.replace(',', '').split())] = text

    assert option_help == expected

    for name, summary in COMMANDS:
        command = cli.get_command(ctx, name)
        assert command is not None
        assert command.help == summary
        for alias in ALIASES.get(name, ()):
            assert cli.get_command(ctx, alias) is command


def test_render_help_lists_all_commands():
    text = render_help('fcbyk')
    assert text.startswith('Usage: fcbyk [OPTIONS] COMMAND [ARGS]...')
    for name in commands.__all__:
        label = command_label(name)
        assert any(line.startswith('  {0} '.format(label)) for line in text.splitlines())


@pytest.mark.parametrize('args', [['-v'], ['--paths'], ['-h'], []])
def test_info_flags_do_not_import_third_party(args):
    """-v / --paths / -h / 无参数时不导入 click、flask 等第三方库"""
    code = (
        "import sys\n"
        "from fcbyk.cli import main\n"
        "main({0!r})\n"
        "assert 'click' not in sys.modules, 'click 被导入'\n"
        "assert 'flask' not in sys.modules, 'flask 被导入'\n"
        "assert 'psutil' not in sys.modules, 'psutil 被导入'\n"
    ).format(args)
    # 让子进程能找到 src 目录下的包（源码树未安装时也能跑）
    package_parent = os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    )
    env = dict(os.environ)
    env['PYTHONPATH'] = package_parent + os.pathsep + env.get('PYTHONPATH', '')

    result = subprocess.run(
        [sys.executable, '-c', code],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
    )
    assert result.returncode == 0, result.stderr.decode('utf-8', 'replace')
