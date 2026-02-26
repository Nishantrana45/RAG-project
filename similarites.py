import pandas as pd
import joblib
import requests
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import ollama

def create_embedding(text_list):
    batch = ollama.embed(
        model= "bge-m3",
        input= text_list
        
    )
    return batch["embeddings"]

def inference(prompt):
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    return r.json()["response"]

df = joblib.load("embeddings.joblib")
incoming_query = input("Ask me question: ")
question_embedding = create_embedding([incoming_query])[0]
similarities = cosine_similarity(np.vstack(df["embedding"]),[question_embedding]).flatten()
top_result = 5
max_idx = similarities.argsort()[::-1][:top_result]
context = "\n".join(df.loc[max_idx]["text"].tolist())
prompt = f"""
You are a helpful assistant.
Answer the question using ONLY the provided context.

Context:
{context}

Question:
{incoming_query}

Answer:
"""

response = inference(prompt)

print(response)

with open("prompt.txt", "w") as f:
    f.write(prompt)

with open("response.txt", "w") as f:
    f.write(response)
