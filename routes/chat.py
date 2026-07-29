from fastapi import APIRouter
from pydantic import BaseModel
from tools.vector_search import vector_search
from memory.memory_store import save_message, get_history
from llm_helper import get_llm_response
from datetime import date

router = APIRouter()

class ChatRequest(BaseModel):
    question: str
    session_id: str = "default"

@router.post("/chat")
async def chat(request: ChatRequest):
    
    # Today's date
    today = date.today()
    
    # Check if greeting
    greetings = ["hii", "hi", "hello", "hey",
                 "good morning", "good evening",
                 "good afternoon", "howdy"]
    
    if request.question.lower().strip() in greetings:
        return {
            "question": request.question,
            "answer": "Hello! 👋 I am your AI Procurement Assistant! How can I help you today?",
            "session_id": request.session_id
        }
    
    # Get conversation history
    history = get_history(request.session_id)
    
    # Search documents
    context = vector_search(request.question)
    
    # Build history text
    history_text = ""
    for h in history:
        history_text += f"{h['role']}: {h['message']}\n"
    
    # Build smart prompt
    prompt = f"""
    You are an AI Procurement Assistant.
    Today's Date: {today}
    
    Conversation History:
    {history_text}
    
    Document Content:
    {context}
    
    User Question: {request.question}
    
    Instructions:
    - Answer ONLY based on user question
    - If question is about invoice → answer from document
    - If question is general → give short helpful answer
    - Keep answer short and clear
    - Always mention exact amounts and dates
    - For overdue amount questions:
      * Check payment due date from document
      * Compare with today's date {today}
      * If due date passed → remaining amount is overdue
      * If due date not passed → say no overdue amount yet
    """
    
    answer = get_llm_response(prompt)
    
    save_message(request.session_id, "user", request.question)
    save_message(request.session_id, "assistant", answer)
    
    return {
        "question": request.question,
        "answer": answer,
        "session_id": request.session_id
    }