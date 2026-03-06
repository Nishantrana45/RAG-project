import os
import json

def chunk_text(text, chunk_size):
    chunks = []
    words = text.split()
    temp = []

    current_len = 0

    for word in words:
        temp.append(word)
        current_len += len(word) + 1
        if current_len >= chunk_size:
            chunks.append({"text": " ".join(temp)})
            temp = []
            current_len = 0

    if temp:
        chunks.append({"text": " ".join(temp)})

    return {"chunks": chunks}

def process_all_texts():
    for filename in os.listdir("texts"):
        if filename.endswith(".txt"):
            input_path = os.path.join("texts", filename)
            output_path = os.path.join("jsons", filename.replace(".txt", ".json"))

            with open(input_path, "r", encoding="utf-8") as f:
                text = f.read()

            chunked_data = chunk_text(text, 100)

            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(chunked_data, f, indent=2, ensure_ascii=False)

            print(f"✅ Converted: {filename} → {output_path}")

process_all_texts()  

