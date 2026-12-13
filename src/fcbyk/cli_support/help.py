"""顶层帮助 / 横幅的快速输出。

`fcbyk -h` 和直接运行 `fcbyk` 都走这里：只依赖标准库，
不导入 click、flask 等第三方依赖，输出内容与 click 生成的帮助保持一致
（一致性由 tests/test_cli.py 校验）。
"""

import os
import sys

from .helpers import banner

# 子命令及其一句话说明，同时供各子命令的 click 命令定义复用
COMMANDS = [
    ("lansend", "Start a local web server for sharing files over LAN"),
    ("pick", "Start web picker server"),
    ("slide", "Start PPT remote control server, control slides via mobile web page"),
]

# 子命令简写（别名），帮助中与完整名称一起展示，如 "lansend, ls"
ALIASES = {
    "lansend": ("ls",),
    "slide": ("ppt",),
}

# 顶层选项，与 cli_support/group.py 中的 click 选项保持一致
OPTIONS = [
    ("-v, --version", "Show version and exit."),
    ("--paths", "Show data directory paths."),
    ("-h, --help", "Show this message and exit."),
]

# click 默认终端宽度，以及命令列表中名称列的缩进（2 个空格 + 4）
_HELP_WIDTH = 80
_COMMAND_LIST_INDENT = 6


def command_summary(name):
    """返回子命令的一句话说明"""
    for cmd_name, summary in COMMANDS:
        if cmd_name == name:
            return summary
    raise KeyError(name)


def command_label(name):
    """返回帮助中展示的命令名，如 ``lansend, ls``"""
    return ", ".join((name,) + ALIASES.get(name, ()))


def resolve_alias(name):
    """把简写解析成规范的子命令名，不是简写时原样返回"""
    for canonical, aliases in ALIASES.items():
        if name in aliases:
            return canonical
    return name


def short_help(text, limit=45):
    """按 click 规则截断短帮助，等价 click.utils.make_default_short_help"""
    paragraph_end = text.find("\n\n")
    if paragraph_end != -1:
        text = text[:paragraph_end]

    words = text.split()
    if not words:
        return ""

    total_length = 0
    last_index = len(words) - 1
    for index, word in enumerate(words):
        total_length += len(word) + (1 if index > 0 else 0)
        if total_length > limit:
            break
        if word[-1] == ".":
            return " ".join(words[: index + 1])
        if total_length == limit and index != last_index:
            break
    else:
        return " ".join(words)

    total_length += 3
    while index > 0:
        total_length -= len(words[index]) + 1
        if total_length <= limit:
            break
        index -= 1
    return " ".join(words[:index]) + "..."


def detect_program_name(path=None):
    """推断命令行程序名，等价 click.utils._detect_program_name"""
    if not path:
        path = sys.argv[0]

    package = getattr(sys.modules.get("__main__"), "__package__", None)
    if package is None or package == "":
        return os.path.basename(path)

    name = os.path.splitext(os.path.basename(path))[0]
    module = package if name == "__main__" else "{0}.{1}".format(package, name)
    return "python -m {0}".format(module.lstrip("."))


def render_help(prog_name=None):
    """生成顶层帮助文本（不含结尾换行）"""
    prog_name = prog_name or detect_program_name()

    lines = ["Usage: {0} [OPTIONS] COMMAND [ARGS]...".format(prog_name), "", "Options:"]
    width = max(len(option) for option, _ in OPTIONS)
    for option, text in OPTIONS:
        lines.append("  {0}{1}  {2}".format(option, " " * (width - len(option)), text))

    lines.extend(["", "Commands:"])
    labels = [(command_label(name), summary) for name, summary in COMMANDS]
    width = max(len(label) for label, _ in labels)
    limit = _HELP_WIDTH - _COMMAND_LIST_INDENT - width
    for label, summary in labels:
        lines.append(
            "  {0}{1}  {2}".format(
                label, " " * (width - len(label)), short_help(summary, limit)
            )
        )

    return "\n".join(lines)


def print_help():
    """等价 `fcbyk -h`"""
    print(render_help())
    print()


def print_banner_and_help():
    """等价不带参数运行 `fcbyk`"""
    print(banner)
    print(render_help())
    print()
