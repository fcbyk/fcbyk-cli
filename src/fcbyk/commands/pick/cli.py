import click

from fcbyk.cli_support.guard import check_port
from fcbyk.cli_support.help import command_summary

from .controller import start_web_server
from .service import PICK_DATA_FILE, PICK_REDEEM_CODES_FILE

@click.command(
    name='pick',
    help=command_summary('pick'),
    context_settings=dict(help_option_names=['-h', '--help']),
)
@click.option('--port', '-p', default=80, show_default=True, type=int, help='Port for web mode')
@click.option('--no-browser', is_flag=True, help='Do not auto-open browser in web mode')
@click.option('--files','-f', type=click.Path(exists=True, dir_okay=True, file_okay=True, readable=True, resolve_path=True), help='Start web file picker with given file')
@click.option('--password', '-pw', is_flag=True, default=False, help='Prompt to set admin password (default: 123456 if not set)')
@click.option('--paths', is_flag=True, default=False, help='Show persistent data paths and exit')
@click.pass_context
def pick(ctx, port, no_browser, files, password, paths):

    # 查看持久化路径后直接退出，不启动服务
    if paths:
        click.echo('Data file: {0}'.format(PICK_DATA_FILE))
        click.echo('Redeem codes file: {0}'.format(PICK_REDEEM_CODES_FILE))
        return

    # 端口占用检测
    if not check_port(port):
        return

    # 根据 -pw 参数决定是否设置密码
    if password:
        admin_password = click.prompt(
            'Admin password (press Enter to use default: 123456)',
            hide_input=True,
            default='123456',
            show_default=False,
        )
        if not admin_password:
            admin_password = '123456'
    else:
        admin_password = '123456'

    if files:
        start_web_server(
            port=port,
            no_browser=no_browser,
            files_root=files,
            admin_password=admin_password,
        )
        return

    # 默认启动普通 Web 抽奖
    start_web_server(port, no_browser, admin_password=admin_password)
