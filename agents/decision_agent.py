from llm_helper import get_llm_response

class DecisionAgent:
    def __init__(self):
        self.name = "Decision Agent"
    
    def decide(self, query: str, research_data: dict) -> str:
        print(f"[Decision Agent] Making decision for: {query}")
        
        prompt = f"""
        You are an AI Procurement Assistant.
        
        User Question: {query}
        
        Document Context:
        {research_data.get('document_results', 'No document results')}
        
        Web Research:
        {research_data.get('web_results', 'No web results')}
        
        Based on the above information please provide:
        1. Direct answer to the question
        2. Key insights from documents
        3. Additional information from web
        4. Final recommendation
        
        Be clear, accurate and helpful.
        """
        return get_llm_response(prompt)