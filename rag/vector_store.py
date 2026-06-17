import faiss
import numpy as np
import pickle
import os
from config import FAISS_INDEX_PATH
from typing import List, Tuple

# Global storage
chunks_store = []
index = None

def create_index(embeddings: np.ndarray):
    """Create FAISS index from embeddings"""
    global index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype('float32'))

def add_chunks(chunks: List[str], embeddings: np.ndarray):
    """Add chunks and their embeddings to store"""
    global chunks_store, index
    chunks_store.extend(chunks)
    
    if index is None:
        create_index(embeddings)
    else:
        index.add(embeddings.astype('float32'))
    
    save_store()

def search(query_embedding: np.ndarray, top_k: int = 5) -> List[str]:
    """Search for similar chunks"""
    global index, chunks_store
    
    if index is None:
        return []
    
    distances, indices = index.search(
        query_embedding.astype('float32'), top_k
    )
    
    results = []
    for i in indices[0]:
        if i < len(chunks_store):
            results.append(chunks_store[i])
    
    return results

def save_store():
    """Save index and chunks to disk"""
    os.makedirs(FAISS_INDEX_PATH, exist_ok=True)
    
    faiss.write_index(
        index, 
        f"{FAISS_INDEX_PATH}/index.faiss"
    )
    
    with open(f"{FAISS_INDEX_PATH}/chunks.pkl", "wb") as f:
        pickle.dump(chunks_store, f)

def load_store():
    """Load index and chunks from disk"""
    global index, chunks_store
    
    index_file = f"{FAISS_INDEX_PATH}/index.faiss"
    chunks_file = f"{FAISS_INDEX_PATH}/chunks.pkl"
    
    if os.path.exists(index_file):
        index = faiss.read_index(index_file)
    
    if os.path.exists(chunks_file):
        with open(chunks_file, "rb") as f:
            chunks_store = pickle.load(f)