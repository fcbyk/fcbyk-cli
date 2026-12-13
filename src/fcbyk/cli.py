#!/usr/bin/env python3
"""fcbyk 命令行入口。

-v / --paths / -h 以及不带参数的运行都只输出文本，
这里在导入 click、flask 等依赖之前直接短路处理，
避免为了一行信息付出上千毫秒的导入开销。
"""

import sys


def _handle_info_flags(argv):
    """处理只打印信息的顶层选项，已处理返回 True"""
    if not argv:
        from fcbyk.cli_support.help import print_banner_and_help
        print_banner_and_help()
        return True

    if len(argv) != 1:
        return False

    flag = argv[0]
    if flag in ('-v', '--version'):
        from fcbyk.cli_support.callbacks import print_version
        print_version()
    elif flag == '--paths':
        from fcbyk.cli_support.callbacks import print_paths
        print_paths()
    elif flag in ('-h', '--help'):
        from fcbyk.cli_support.help import print_help
        print_help()
    else:
        return False

    return True


def main(argv=None):
    """控制台脚本入口"""
    argv = sys.argv[1:] if argv is None else list(argv)

    if _handle_info_flags(argv):
        return

    from fcbyk.cli_support.group import cli
    cli.main(args=argv)


if __name__ == "__main__":
    main()
