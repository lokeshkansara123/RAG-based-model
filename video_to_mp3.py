import os
import subprocess

files = os.listdir('Videos')
for file in files:
    Numbers=file.split(" _ ")[0]
    print(Numbers)
    subprocess.run(["ffmpeg","-i",f"Videos/{file}",f"audios/{Numbers}.mp3"])

