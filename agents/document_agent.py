from rag.document_loader import load_document
from rag.chunker import chunk_text
from rag.embedder import get_embeddings
from rag.vector_store import add_chunks, load_store
import os

class DocumentAgent:
    def __init__(self):
        self.name = "Document Agent"
        load_store()
    
    def process(self, file_path: str) -> dict:
        """Read, chunk, embed and store document"""
        
        print(f"[Document Agent] Processing: {file_path}")
        
        # Step 1 - Load document
        print("[Document Agent] Step 1: Loading document...")
        text = load_document(file_path)
        
        if not text:
            return {
                "status": "error",
                "message": "Could not extract text from document"
            }
        
        # Step 2 - Chunk text
        print("[Document Agent] Step 2: Chunking text...")
        chunks = chunk_text(text)
        
        # Step 3 - Get embeddings
        print("[Document Agent] Step 3: Creating embeddings...")
        embeddings = get_embeddings(chunks)
        
        # Step 4 - Store in FAISS
        print("[Document Agent] Step 4: Storing in FAISS...")
        add_chunks(chunks, embeddings)
        
        print(f"[Document Agent] Done! {len(chunks)} chunks stored.")
        
        return {
            "status": "success",
            "message": f"Document processed successfully",
            "chunks_count": len(chunks),
            "file": os.path.basename(file_path)
        }