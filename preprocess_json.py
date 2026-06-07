import os
import json
import requests
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embedding(text_list):
    """Send a list of texts to Ollama and return embeddings."""
    r = requests.post(
        "http://localhost:11434/api/embed",
        json={"model": "bge-m3", "input": text_list}
    )
    r.raise_for_status()
    return r.json()['embeddings']

jsons = os.listdir("jsons")
my_dicts = []
chunk_id = 0

for json_file in jsons:
    with open(f"jsons/{json_file}") as f:
        data = json.load(f)

  
    texts = [item['text'] for item in data if 'text' in item]
    if not texts:
        continue

    print(f"Creating embeddings for {json_file} - {len(texts)} items...")
    embeddings = create_embedding(texts) 

    for item, emb in zip([item for item in data if 'text' in item], embeddings):
        item['chunk_id'] = chunk_id
        item['embedding'] = emb
        chunk_id += 1
        my_dicts.append(item)
df = pd.DataFrame.from_records(my_dicts)
joblib.dump(df,'embeddings.joblib')

