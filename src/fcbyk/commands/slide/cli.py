"""
slide 命令行接口模块
提供 PPT 远程控制的 CLI 命令
"""
import click
import webbrowser

from fcbyk.utils.network import get_private_networks
from fcbyk.cli_support.guard import check_port
from fcbyk.cli_support.help import command_summary

from .service import SlideService
from .controller import create_slide_app
from fcbyk.cli_support.output import echo_network_urls, copy_to_clipboard


@click.command(
    name="slide",
    help=command_summary("slide"),
    context_settings=dict(help_option_names=["-h", "--help"]),
)
@click.option(
    "-p",
    "--port",
    default=80,
    help="Web server port (default: 80)",
)
@click.option("-nb", "--no-browser", is_flag=True, help="Disable automatic browser opening")
def slide(port, no_browser):
    """启动 PPT 远程控制服务器"""

    password = ""
    while not password:
        password = click.prompt(
            "Please set access password",
            hide_input=True,
            confirmation_prompt=True,
        )
        if not password:
            click.echo(" Error: Password cannot be empty")

    # 端口占用检测
    if not check_port(port):
        return

    click.echo()

    # 创建服务
    service = SlideService(password)

    # 创建 Flask 应用和 SocketIO
    app, socketio = create_slide_app(service)
    
    # 获取网络信息
    private_networks = get_private_networks()
    local_ip = private_networks[0]["ips"][0]
        
    # 显示启动信息
    click.echo(f" PPT Remote Control Server")
    echo_network_urls(private_networks, port, include_virtual=True)
    click.echo(f" Open the URL above on your mobile device to control")

    # 复制 URL 到剪贴板
    copy_to_clipboard(f"http://{local_ip}:{port}")
    
    if not no_browser:
        webbrowser.open(f"http://{local_ip}:{port}")
    click.echo()

    socketio.run(app, host='0.0.0.0', port=port, allow_unsafe_werkzeug=True)
