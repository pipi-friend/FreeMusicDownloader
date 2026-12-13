import logging
from rich.logging import RichHandler
from download import solo,solo_singer,due,due_singer
import requests as r
import subprocess
from art import *
import ctypes

ctypes.windll.kernel32.SetConsoleTitleW("FreeMusicDownloader")
def run_quiet(cmd: str) -> bool:
    result = subprocess.run(
        cmd,
        shell=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0

logging.basicConfig(
    level="INFO",
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(rich_tracebacks=True)]
)
running = False
platform = 'bilibili'
logging.info('There is a creeper!')
logging.info('正在检查环境变量ing')
if run_quiet('ffmpeg -version'):
    running = True
    errors = 0
    # logging.info('真棒,环境正常!')
    logging.info('初始化完成！')
    logging.info('正在检查服务器连接状态...')
    healthy = r.get('https://music.op.wiki/health')
    if healthy.status_code == 200:
        logging.info('连接正常！')
        tprint('FreeMusicDownloader')
        print('——————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————')
        print('FreeMusicDownloader是一个免费的开源项目,用于从不同音源快速下载音乐， 不涉及版权问题。我们使用了https://music.op.wiki/的api请支持原作者')
        print('——————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————')
    else:
        logging.error('连接失败，返回为'+healthy.status_code)
        running = False
        input()

else:
    logging.warning('你没有安装ffmpeg框架,或是已经安装但未添加到环境变量？')
    logging.warning('请先下载ffmpeg并将他加入系统环境变量https://www.bilibili.com/video/BV1qw4m1d7hx/?spm_id_from=333.337.search-card.all.click')
    input()


while running:
    method = input('\n\n你希望如何下载音乐？\n[1]使用音乐名与歌手名称下载(推荐)\n[2]仅仅使用音乐名(可能会下载到奇奇怪怪的音频)\n[3]使用多个音乐名与歌手名称\n[4]仅使用多个音乐名\n[5]更换音源(当前为'+platform+")\n")
    if method == '1':
        songs = input('请输入歌曲名称\n')
        singer = input('请输入歌手名称\n')
        solo_singer(songs,singer,platform)
        songs = None
        singer = None
    elif method == '2':
        songs = input('请输入歌曲名称\n')
        solo(songs,platform)
        songs = None
    elif method == '3':
        songs_list = input('请输入一个写有你希望下载音乐的.txt文件路径')
        singer_list = input('请输入一个写有以上音乐歌手的.txt文件路径')
        due_singer(songs_list,singer_list)
        songs_list = None
        singer_list = None
    elif method == '4':
        songs_list = input('请输入一个写有你希望下载音乐的.txt文件路径')
        due(songs_list)

    elif method == '5':
        logging.info('↓请选择一个音源↓')
        music_from = input('\n\n[1]Apple Music\n[2]Bilibili\n[3]酷狗音乐\n[4]网易云音乐\n[5]汽水音乐\n[6]QQ 音乐(有风险需谨慎)\n[7]YouTube Music(国内真的能用吗)\n')

        if music_from == '1':
            platform = 'applemusic'

        elif music_from == '2':
            platform = 'bilibili'

        elif music_from == '3':
            platform = 'kugou'

        elif music_from == '4':
            platform = 'netease'

        elif music_from == '5':
            platform = 'soda'

        elif music_from == '6':
            platform = 'tencent' 

        elif music_from == '7':
            platform = 'youtubemusic'   

        else:
            logging.warning('这好像不是一个合法输入')    

    else:
        logging.error('这好像不是一个合法的输入')
        errors += 1
        if errors == 3:
            logging.error('崩！')
            running = False
