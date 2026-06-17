from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL
from typing import List
import numpy as np

# Load model once
model = SentenceTransformer(EMBEDDING_MODEL)

def get_embeddings(texts: List[str]) -> np.ndarray:
    """Convert list of texts to embeddings"""
    embeddings = model.encode(texts)
    return embeddings

def get_single_embedding(text: str) -> np.ndarray:
    """Convert single text to embedding"""
    embedding = model.encode([text])
    return embedding