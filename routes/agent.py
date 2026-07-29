from fastapi import APIRouter
from pydantic import BaseModel
from tools.vector_search import vector_search
from tools.web_search import web_search
from tools.summarizer import summarize_contract
from tools.risk_analyzer import analyze_risk
from memory.memory_store import save_message, get_history
from llm_helper import get_llm_response
from datetime import date

router = APIRouter()

class AgentRequest(BaseModel):
    task: str
    session_id: str = "default"

@router.post("/agent/run")
async def run_agent(request: AgentRequest):
    """Single Smart Agent with memory"""
    
    # Today's date
    today = date.today()
    
    # Simple greeting check
    greetings = ["hii", "hi", "hello", "hey",
                 "good morning", "good evening"]
    
    if request.task.lower().strip() in greetings:
        return {
            "task": request.task,
            "result": "Hello! 👋 I am your AI Procurement Assistant! How can I help you today?",
            "session_id": request.session_id
        }
    
    # Step 1 - Get conversation memory
    history = get_history(request.session_id)
    history_text = ""
    for h in history:
        history_text += f"{h['role']}: {h['message']}\n"
    
    # Step 2 - Search documents
    doc_results = vector_search(request.task)
    
    # Step 3 - Search web
    web_results = web_search(request.task)
    
    # Step 4 - Check if summarization needed
    summary = ""
    if any(word in request.task.lower()
           for word in ["summarize", "summary", "summarise"]):
        summary = summarize_contract(doc_results)
    
    # Step 5 - Check if risk analysis needed
    risk = ""
    if any(word in request.task.lower()
           for word in ["risk", "analyze", "analyse"]):
        risk = analyze_risk(doc_results)
    
    # Step 6 - Build smart prompt
    prompt = f"""
    You are a Smart AI Procurement Assistant with memory.
    Today's Date: {today}
    
    Conversation History:
    {history_text}
    
    User Task: {request.task}
    
    Document Information:
    {doc_results}
    
    Web Research:
    {web_results}
    
    {f"Summary: {summary}" if summary else ""}
    {f"Risk Analysis: {risk}" if risk else ""}
    
    Instructions:
    - Use conversation history to remember context
    - Answer directly and clearly
    - Use document information if available
    - Use web research for extra information
    - Keep response concise and helpful
    - For overdue amount questions:
      * Check payment due date from document
      * Compare with today's date {today}
      * If due date already passed → remaining amount is overdue
      * If due date not passed yet → say no overdue amount
      * Always mention both due date and today's date
    """
    
    # Step 7 - Get answer
    result = get_llm_response(prompt)
    
    # Step 8 - Save to memory
    save_message(request.session_id, "user", request.task)
    save_message(request.session_id, "assistant", result)
    
    return {
        "task": request.task,
        "result": result,
        "session_id": request.session_id
    }