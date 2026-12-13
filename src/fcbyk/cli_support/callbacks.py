"""CLI 命令回调函数"""
import click
import os


def get_version():
    """获取版本号"""
    try:
        from importlib import metadata
        return metadata.version("fcbyk-cli")
    except Exception:
        try:
            import pkg_resources
            return pkg_resources.get_distribution("fcbyk-cli").version
        except Exception:
            return "unknown"


def version_callback(ctx, param, value):
    """版本号回调，输出纯文本版本信息"""
    if not value or ctx.resilient_parsing:
        return

    import sys

    click.echo("fcbyk {0} (Python {1})".format(get_version(), sys.version.split()[0]))
    ctx.exit()


def paths_callback(ctx, param, value):
    """Callback for --paths option to show file paths."""
    if not value or ctx.resilient_parsing:
        return
    from fcbyk import defaults
    from fcbyk.utils import storage
    
    config_path = storage.get_path(defaults.CONFIG_FILE)
    data_dir = os.path.dirname(config_path)
    log_dir = os.path.join(data_dir, "log")
    
    click.echo("数据目录: {}".format(data_dir))
    click.echo("日志目录: {}".format(log_dir))
    click.echo("配置文件: {}".format(config_path))
    ctx.exit()
