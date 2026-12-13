def test_lansend_help():
    from click.testing import CliRunner
    from fcbyk.cli_support.group import cli

    runner = CliRunner()
    for flag in ["--help", "-h"]:
        r = runner.invoke(cli, ["lansend", flag])
        assert r.exit_code == 0
        assert "Usage:" in r.output
        assert "Show this message and exit." in r.output
