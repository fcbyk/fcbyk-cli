import click
from typing import Any


def colored_key_value(key: str, value: Any, key_color: str = 'cyan', value_color: str = 'yellow') -> str:
    """
    返回格式化后的彩色 key:value 字符串。

    Args:
        key (str): 字段名
        value (Any): 字段值
        key_color (str): key 的颜色
        value_color (str): value 的颜色

    Returns:
        str: 彩色格式化字符串
    """
    return f"{click.style(str(key), fg=key_color)}: {click.style(str(value), fg=value_color)}"


def echo_network_urls(networks: list, port: int, include_virtual: bool = False):
    """
    打印可访问的本地和局域网 URL，支持彩色高亮。

    Args:
        networks (list[dict]): get_private_networks() 返回的网卡信息列表
        port (int): 端口号
        include_virtual (bool): 是否显示虚拟网卡（如 VMware、Docker）

    输出示例：
        Local: http://localhost:5173
        Local: http://127.0.0.1:5173
        [Ethernet] Network URL: http://192.168.0.101:5173
    """
    # 本地访问地址
    for host in ["localhost", "127.0.0.1"]:
        click.echo(colored_key_value(" Local", f"http://{host}:{port}", key_color=None, value_color="cyan"))

    # 局域网访问
    for net in networks:
        if net['virtual'] and not include_virtual:
            continue  # 跳过虚拟网卡

        for ip in net["ips"]:
            # 排除回环地址，避免与前面的本地地址重复
            if ip == "127.0.0.1":
                continue
            click.echo(colored_key_value(f" [{net['iface']}] Network URL:", f"http://{ip}:{port}", key_color=None, value_color="cyan"))

def copy_to_clipboard(text: str, label: str = "URL", output_prefix: str = " ", silent: bool = False):
    """
    将文本复制到剪贴板，并根据结果打印 Click 提示。
    
    text: 要复制的内容
    label: 内容的名称，用于提示语（如 "URL", "Password" 等）
    output_prefix: 输出前缀（默认空格）
    silent: 是否静默执行（不打印提示）
    """
    import pyperclip

    try:
        pyperclip.copy(text)
        if not silent:
            click.echo(f"{output_prefix}{label} has been copied to clipboard")
    except Exception:
        if not silent:
            click.echo(f"{output_prefix}Warning: Could not copy {label} to clipboard")
