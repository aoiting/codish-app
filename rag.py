# 1st
def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def split_into_chunks(text, chunk_size=300, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap
    return chunks


text = load_text("data/topic01.txt")
print("Total characters:", len(text))

chunks = split_into_chunks(text)
print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print("--- chunk", i, "---")
    print(chunk[:80])




# 2nd
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
chunk_vectors = model.encode(chunks)

print("Vector shape:", chunk_vectors.shape)
print("First chunk, first 5 numbers:", chunk_vectors[0][:5])




# 3rd
import numpy as np

question = "for loop 點樣寫？"
question_vector = model.encode([question])[0]

scores = []
for i, vector in enumerate(chunk_vectors):
    top = np.dot(question_vector, vector)
    bottom = np.linalg.norm(question_vector) * np.linalg.norm(vector)
    score = float(top / bottom)
    scores.append((score, i))

scores.sort(reverse=True)

print("Question:", question)
for score, i in scores[:3]:
    print("--- chunk", i, "score:", round(score, 3), "---")
    print(chunks[i][:100])