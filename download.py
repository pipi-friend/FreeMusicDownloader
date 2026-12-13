import requests as r
import wget
import logging
from rich.logging import RichHandler
from read import read
from rename import m4a_to_mp3
import time
import os

def solo_singer(name:str,singer:str,music_from:str):
    search_r = True
    retry = False
    fail = []
    for i in range(3):
        if search_r:
            try:
                # platform = 'bilibili'
                post_json = {}
                search = r.get('https://music.op.wiki/api/v1/search?platform='+music_from+'&q='+name+singer)
                
                search = search.json()
                logging.info('搜索到音乐！')
                search = search[0]
                search = search['id']
                
                retry = True
                search_r = False
            except:
                logging.error('搜索时出现问题')

    post_json['platform'] = music_from
    post_json['song_id'] = search
    post_json['query'] = name+" "+singer
    for i in range(3):
        if retry:
            try:
                download = r.post('https://music.op.wiki/api/v1/playbacks',json=post_json)
                download = download.json()
                download = download['playback']
                download = download['audio_url']
                logging.info('download = %s',download)
                logging.info('开始下载！'+">>>"+name+"<<<")
                filename = wget.download(download,out='./')
                word = filename.split(".")
                os.rename(filename,name+'.'+word[-1])
                # m4a_to_mp3(filename,'./'+name+'.mp3')
                # try:
                #     os.remove('./'+filename)
                # except:
                #     pass
                retry = False
            except:
                logging.error("下载失败，正在重试...")
                if i == 2:
                    logging.error('重试失败')
                    fail.append(name)

    return fail
    time.sleep(5)
def solo(name:str,music_from:str):
    search_r = True
    retry = False
    fail = []
    for i in range(3):
        if search_r:
            try:
                post_json = {}
                search = r.get('https://music.op.wiki/api/v1/search?platform='+music_from+'&q='+name)
                
                search = search.json()
                logging.info('搜索到音乐！')
                search = search[0]
                search = search['id']
                
                retry = True
                search_r = False
            except:
                logging.error('搜索时出现问题')

    post_json['platform'] = music_from
    post_json['song_id'] = search
    post_json['query'] = name
    for i in range(3):
        if retry:
            try:
                download = r.post('https://music.op.wiki/api/v1/playbacks',json=post_json)
                download = download.json()
                download = download['playback']
                download = download['audio_url']
                logging.info('download = %s',download)
                logging.info('开始下载！'+">>>"+name+"<<<")
                filename = wget.download(download,out='./')
                filename = wget.download(download,out='./')
                word = filename.split(".")
                os.rename(filename,name+'.'+word[-1])
                # m4a_to_mp3(filename,'./'+name+'.mp3')
                # try:
                #     os.remove('./'+filename)
                # except:
                #     pass
                retry = False
            except:
                logging.error("下载失败，正在重试...")
                if i == 2:
                    logging.error('重试失败')
                    fail.append(name)

    return fail
    time.sleep(5)
def due(path:str,music_from:str):
    songs_list = read(path)
    for i in songs_list:
        solo(i,music_from)

def due_singer(path1:str,path2:str,music_from:str):
    
    songs_list = read(path1)
    singer_list = read(path2)
    if len(songs_list) == len(singer_list):
        for i in songs_list:
            for b in singer_list:
                solo_singer(i,b,music_from)

    else:
        logging.warning('似乎有一首音乐未指定歌手？请尝试为他指定歌手后再来喵~')

