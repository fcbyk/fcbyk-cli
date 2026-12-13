"""fcbyk 子命令注册表。

只保存子命令名字，具体模块在真正执行时才导入，
避免顶层导入 flask 等重依赖。
"""

import importlib

__all__ = ['lansend', 'pick', 'slide']


def load_command(name):
    """按名字导入并返回子命令对应的 click 命令对象"""
    module = importlib.import_module('fcbyk.commands.{0}.cli'.format(name))
    return getattr(module, name)
