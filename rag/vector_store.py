import faiss
import numpy as np
import pickle
import os
from config import FAISS_INDEX_PATH
from typing import List

chunks_store = []
index = None

def reset_store():
    """Clear everything — memory and disk"""
    global chunks_store, index
    chunks_store = []
    index = None
    
    # Delete old files from disk
    index_file = f"{FAISS_INDEX_PATH}/index.faiss"
    chunks_file = f"{FAISS_INDEX_PATH}/chunks.pkl"
    
    if os.path.exists(index_file):
        os.remove(index_file)
    if os.path.exists(chunks_file):
        os.remove(chunks_file)

def create_index(embeddings: np.ndarray):
    global index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype('float32'))

def add_chunks(chunks: List[str], embeddings: np.ndarray):
    global chunks_store, index
    chunks_store.extend(chunks)
    if index is None:
        create_index(embeddings)
    else:
        index.add(embeddings.astype('float32'))
    save_store()

def search(query_embedding: np.ndarray, top_k: int = 3) -> List[str]:
    global index, chunks_store
    if index is None:
        return []
    top_k = min(top_k, len(chunks_store))
    distances, indices = index.search(
        query_embedding.astype('float32'), top_k
    )
    results = []
    for i in indices[0]:
        if i != -1 and i < len(chunks_store):
            results.append(chunks_store[i])
    return results

def save_store():
    os.makedirs(FAISS_INDEX_PATH, exist_ok=True)
    faiss.write_index(index, f"{FAISS_INDEX_PATH}/index.faiss")
    with open(f"{FAISS_INDEX_PATH}/chunks.pkl", "wb") as f:
        pickle.dump(chunks_store, f)

def load_store():
    global index, chunks_store
    index_file = f"{FAISS_INDEX_PATH}/index.faiss"
    chunks_file = f"{FAISS_INDEX_PATH}/chunks.pkl"
    if os.path.exists(index_file):
        index = faiss.read_index(index_file)
    if os.path.exists(chunks_file):
        with open(chunks_file, "rb") as f:
            chunks_store = pickle.load(f)