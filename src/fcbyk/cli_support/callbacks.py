"""CLI 命令回调函数。

这里不导入 click：版本号这类只打印信息的功能
在 fcbyk.cli 的快速路径中会直接调用 print_version。
"""


def get_version():
    """获取版本号"""
    try:
        from fcbyk import __version__
    except Exception:
        __version__ = ""

    if __version__:
        return __version__

    try:
        from importlib import metadata  # novermin: 3.8+，3.6 走下方 pkg_resources 回退
        return metadata.version("fcbyk-cli")
    except Exception:
        pass

    try:
        import pkg_resources
        return pkg_resources.get_distribution("fcbyk-cli").version
    except Exception:
        return "unknown"


def print_version():
    """输出版本信息"""
    import sys

    print("fcbyk {0} (Python {1})".format(get_version(), sys.version.split()[0]))


def version_callback(ctx, param, value):
    """版本号回调，输出纯文本版本信息"""
    if not value or ctx.resilient_parsing:
        return
    print_version()
    ctx.exit(0)
