from config import CHUNK_SIZE, CHUNK_OVERLAP
from typing import List

def chunk_text(text: str) -> List[str]:
    """Split text into small chunks"""
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - CHUNK_OVERLAP
    
    return chunks