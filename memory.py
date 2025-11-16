import faiss
import numpy as np
from genai import Agent
import json
import os

VECDIM = 384
if os.path.exists("data/vectordb.faiss"):
    index = faiss.read_index("data/vectordb.faiss")
else:
    index = faiss.IndexFlatL2(VECDIM)

vector_memory = {}
embeddings = {}

memory_agent = Agent(
    name="memory",
    model="gemini-2.0-pro",
    instructions="""
        You manage vector memory for each user.
        Operations:
        { "operation": "store", "user_id": "...", "embedding": [...], "text": "..." }
        { "operation": "retrieve", "user_id": "...", "embedding": [...], "k": 3 }
    """
)

def store_vector(user_id, text, embedding):
    global vector_memory, index
    vector = np.array([embedding]).astype("float32")
    index.add(vector)
    vector_memory[index.ntotal - 1] = {"user_id": user_id, "text": text}

def retrieve_similar(embedding, k=3):
    if index.ntotal == 0:
        return []
    D, I = index.search(np.array([embedding]).astype("float32"), k)
    return [vector_memory[i] for i in I[0] if i in vector_memory]
