import whisper
import json
model = whisper.load_model("small")

result = model.transcribe(
    audio="audios/3.mp3",
    language="hi",
    task="transcribe"
)

chunks=[]
for segment in result["segments"]:
    chunks.append({"start":segment["start"],"end":segment["end"],"text":segment["text"]})

print(chunks)
with open("hi","w",encoding="utf-8") as f:
    json.dump(chunks,f,ensure_ascii=False)