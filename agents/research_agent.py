from tools.vector_search import vector_search
from tools.web_search import web_search

class ResearchAgent:
    def __init__(self):
        self.name = "Research Agent"
    
    def research(self, query: str) -> dict:
        """Search documents and web for information"""
        
        print(f"[Research Agent] Researching: {query}")
        
        # Step 1 - Search documents
        print("[Research Agent] Step 1: Searching documents...")
        doc_results = vector_search(query)
        
        # Step 2 - Search web
        print("[Research Agent] Step 2: Searching web...")
        web_results = web_search(query)
        
        print("[Research Agent] Research complete!")
        
        return {
            "query": query,
            "document_results": doc_results,
            "web_results": web_results
        }