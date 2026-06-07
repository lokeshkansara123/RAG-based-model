import whisper
import json
import os

model=whisper.load_model("small")

audios=os.listdir("audios")
for audio in audios:
    print(audio)
    title=audio.split(".")[0]
    result=model.transcribe(
    audio=f"audios/{audio}",
    # title=audio.split(".")[0]
    # result=model.transcribe(
    # audio=f"audios/2",
    language="hi",
    task="translate",
    word_timestamps=False
    )
    chunks=[]
    for segment in result["segments"]:
        chunks.append({"title":title,"start":segment["start"],"end":segment["end"],"text":segment["text"]})
        chunks_with_metadata={"chunks": chunks,"text":result["text"]}
      
        with open(f"json/{audio}.json","w",encoding="utf-8") as f:
            json.dump(chunks,f,ensure_ascii=False)