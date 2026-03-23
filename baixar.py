from  pytubefix import  YouTube
from pytubefix.cli import on_progress

url= ("https://youtu.be/nCM6Uyk5DOU")
yt = YouTube (url,on_progress_callback=on_progress)

ys =yt.streams.get_highest_resulucion()

print('baixando..........')
ys.download()
print('download concluido!!')