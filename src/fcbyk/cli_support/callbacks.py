"""CLI 命令回调函数。

这里不导入 click：版本号 / 路径这类只打印信息的功能
在 fcbyk.cli 的快速路径中会直接调用 print_version / print_paths。
"""

import os


def get_version():
    """获取版本号"""
    try:
        from fcbyk import __version__
    except Exception:
        __version__ = ""

    if __version__:
        return __version__

    try:
        from importlib import metadata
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


def print_paths():
    """输出数据目录相关路径"""
    from fcbyk import defaults
    from fcbyk.utils import storage

    config_path = storage.get_path(defaults.CONFIG_FILE)
    data_dir = os.path.dirname(config_path)
    log_dir = os.path.join(data_dir, "log")

    print("数据目录: {}".format(data_dir))
    print("日志目录: {}".format(log_dir))
    print("配置文件: {}".format(config_path))


def version_callback(ctx, param, value):
    """版本号回调，输出纯文本版本信息"""
    if not value or ctx.resilient_parsing:
        return
    print_version()
    ctx.exit(0)


def paths_callback(ctx, param, value):
    """--paths 回调，输出数据目录相关路径"""
    if not value or ctx.resilient_parsing:
        return
    print_paths()
    ctx.exit(0)
