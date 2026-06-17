from llm_helper import get_llm_response

class DecisionAgent:
    def __init__(self):
        self.name = "Decision Agent"
    
    def decide(self, query: str, research_data: dict) -> str:
        print(f"[Decision Agent] Making decision for: {query}")
        
        # Check if simple greeting
        greetings = ["hii", "hi", "hello", "hey", "good morning", 
                     "good evening", "good afternoon", "howdy"]
        
        if query.lower().strip() in greetings:
            return f"Hello! 👋 I am your AI Procurement Assistant. How can I help you today? You can ask me about:\n\n1. 📄 Upload procurement documents\n2. 💬 Ask questions about contracts or invoices\n3. 🔍 Analyze risks in documents\n4. 📊 Summarize procurement contracts"
        
        # For procurement questions use full analysis
        prompt = f"""
        You are an AI Procurement Assistant.
        
        User Question: {query}
        
        Document Context:
        {research_data.get('document_results', 'No document results')}
        
        Web Research:
        {research_data.get('web_results', 'No web results')}
        
        Instructions:
        - If question is related to documents → answer from document context
        - If question is general → give short helpful answer
        - Keep answer clear and concise
        - Don't give unnecessary long responses
        
        Give a direct and helpful answer!
        """
        
        return get_llm_response(prompt)