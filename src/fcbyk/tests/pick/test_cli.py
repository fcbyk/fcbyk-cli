import importlib
import os


def test_pick_help():
    from click.testing import CliRunner
    from fcbyk.cli_support.group import cli

    runner = CliRunner()
    for flag in ["--help", "-h"]:
        r = runner.invoke(cli, ["pick", flag])
        assert r.exit_code == 0
        assert "Usage:" in r.output
        assert "Show this message and exit." in r.output


def test_pick_default_starts_web(monkeypatch):
    """测试默认启动 Web 服务（端口 80）"""
    pick_cli = importlib.import_module("fcbyk.commands.pick.cli")
    
    called = {}
    
    def _start(port, no_browser, **kwargs):
        called.update({"port": port, "no_browser": no_browser, **kwargs})
    
    monkeypatch.setattr(pick_cli, "start_web_server", _start)
    monkeypatch.setattr(pick_cli, "check_port", lambda *_a, **_k: True)
    
    from click.testing import CliRunner
    
    r = CliRunner().invoke(pick_cli.pick, [])
    assert r.exit_code == 0
    assert called["port"] == 80
    assert called["no_browser"] is False


def test_pick_with_port_option(monkeypatch):
    """测试指定端口启动 Web 服务"""
    pick_cli = importlib.import_module("fcbyk.commands.pick.cli")
    
    called = {}
    
    def _start(port, no_browser, **kwargs):
        called.update({"port": port, "no_browser": no_browser, **kwargs})
    
    monkeypatch.setattr(pick_cli, "start_web_server", _start)
    monkeypatch.setattr(pick_cli, "check_port", lambda *_a, **_k: True)
    
    from click.testing import CliRunner
    
    r = CliRunner().invoke(pick_cli.pick, ["-p", "8080"])
    assert r.exit_code == 0
    assert called["port"] == 8080


def test_pick_no_browser_option(monkeypatch):
    """测试 --no-browser 选项"""
    pick_cli = importlib.import_module("fcbyk.commands.pick.cli")
    
    called = {}
    
    def _start(port, no_browser, **kwargs):
        called.update({"port": port, "no_browser": no_browser, **kwargs})
    
    monkeypatch.setattr(pick_cli, "start_web_server", _start)
    monkeypatch.setattr(pick_cli, "check_port", lambda *_a, **_k: True)
    
    from click.testing import CliRunner
    
    r = CliRunner().invoke(pick_cli.pick, ["--no-browser"])
    assert r.exit_code == 0
    assert called["no_browser"] is True


def test_pick_files_mode_prompts_password(monkeypatch, tmp_path):
    """测试文件模式提示输入密码"""
    pick_cli = importlib.import_module("fcbyk.commands.pick.cli")
    
    f = tmp_path / "a.txt"
    f.write_text("hi", encoding="utf-8")
    
    # 用户输入空 => 使用默认 123456
    monkeypatch.setattr("click.prompt", lambda *_a, **_k: "")
    
    called = {}
    
    def _start(**kwargs):
        called.update(kwargs)
    
    monkeypatch.setattr(pick_cli, "start_web_server", _start)
    monkeypatch.setattr(pick_cli, "check_port", lambda *_a, **_k: True)
    
    from click.testing import CliRunner
    
    # 显式指定高端口，避免 CI/Linux 环境下默认 80 需要 root 权限
    r = CliRunner().invoke(pick_cli.pick, ["-f", str(f), "-pw", "-p", "8888"])
    assert r.exit_code == 0
    assert called["admin_password"] == "123456"


def test_pick_files_mode_custom_password(monkeypatch, tmp_path):
    """测试文件模式自定义密码"""
    pick_cli = importlib.import_module("fcbyk.commands.pick.cli")
    
    f = tmp_path / "a.txt"
    f.write_text("hi", encoding="utf-8")
    
    # 用户输入自定义密码
    monkeypatch.setattr("click.prompt", lambda *_a, **_k: "mypassword")
    
    called = {}
    
    def _start(**kwargs):
        called.update(kwargs)
    
    monkeypatch.setattr(pick_cli, "start_web_server", _start)
    monkeypatch.setattr(pick_cli, "check_port", lambda *_a, **_k: True)
    
    from click.testing import CliRunner
    
    r = CliRunner().invoke(pick_cli.pick, ["-f", str(f), "-pw", "-p", "8888"])
    assert r.exit_code == 0
    assert called["admin_password"] == "mypassword"


def test_pick_paths_option(monkeypatch):
    """测试 --paths 只输出持久化路径，不检查端口也不启动服务"""
    pick_cli = importlib.import_module("fcbyk.commands.pick.cli")

    called = {}

    def _start(*_a, **_k):
        called["started"] = True

    def _check_port(*_a, **_k):
        called["port_checked"] = True
        return True

    monkeypatch.setattr(pick_cli, "start_web_server", _start)
    monkeypatch.setattr(pick_cli, "check_port", _check_port)

    from click.testing import CliRunner

    r = CliRunner().invoke(pick_cli.pick, ["--paths"])
    assert r.exit_code == 0
    assert "data.json" in r.output
    assert "redeem_codes.json" in r.output
    assert os.path.join("pick", "data.json") in r.output
    assert "started" not in called
    assert "port_checked" not in called
