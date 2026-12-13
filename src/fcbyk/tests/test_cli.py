import pytest
from click.testing import CliRunner

from fcbyk.cli import main


def test_version_command():
    runner = CliRunner()
    result = runner.invoke(main, ['--version'])
    assert result.exit_code == 0
    assert 'fcbyk' in result.output
    assert 'Python' in result.output


def test_lansend_command_help():
    runner = CliRunner()
    result = runner.invoke(main, ['lansend', '--help'])
    assert result.exit_code == 0
    assert 'Start a local web server for sharing files over LAN' in result.output

