from rag.embedder import get_single_embedding
from rag.vector_store import search

def vector_search(query: str, top_k: int = 5):
    """Search documents using vector similarity"""
    query_embedding = get_single_embedding(query)
    results = search(query_embedding, top_k)
    
    if not results:
        return "No relevant documents found."
    
    context = "\n\n".join(results)
    return context