from config import CHUNK_SIZE, CHUNK_OVERLAP
from typing import List

def chunk_text(text: str) -> List[str]:
    """Split text into meaningful chunks"""
    
    # Clean text first
    text = text.strip()
    text = ' '.join(text.split())
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + CHUNK_SIZE
        
        # Don't cut in middle of word
        if end < len(text):
            while end > start and text[end] != ' ':
                end -= 1
        
        chunk = text[start:end].strip()
        
        if chunk:
            chunks.append(chunk)
        
        start = end - CHUNK_OVERLAP
        
        if start >= len(text):
            break
    
    return chunks