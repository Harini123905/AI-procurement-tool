from duckduckgo_search import DDGS

def web_search(query: str, max_results: int = 5):
    """Search the web using DuckDuckGo"""
    try:
        results = []
        with DDGS() as ddgs:
            for result in ddgs.text(query, max_results=max_results):
                results.append({
                    "title": result.get("title", ""),
                    "body": result.get("body", ""),
                    "url": result.get("href", "")
                })
        
        if not results:
            return "No web results found."
        
        formatted = ""
        for i, r in enumerate(results, 1):
            formatted += f"{i}. {r['title']}\n"
            formatted += f"   {r['body']}\n"
            formatted += f"   URL: {r['url']}\n\n"
        
        return formatted
    
    except Exception as e:
        return f"Web search failed: {str(e)}"