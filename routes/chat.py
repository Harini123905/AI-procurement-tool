from fastapi import APIRouter
from pydantic import BaseModel
from tools.vector_search import vector_search
from memory.memory_store import save_message, get_history
from llm_helper import get_llm_response

router = APIRouter()

class ChatRequest(BaseModel):
    question: str
    session_id: str = "default"

@router.post("/chat")
async def chat(request: ChatRequest):
    history = get_history(request.session_id)
    context = vector_search(request.question)
    
    history_text = ""
    for h in history:
        history_text += f"{h['role']}: {h['message']}\n"
    
    prompt = f"""
    You are an AI Procurement Assistant.
    
    Conversation History:
    {history_text}
    
    Document Context:
    {context}
    
    User Question: {request.question}
    
    Please answer clearly and accurately based on the context.
    Always mention which document the answer came from.
    """
    
    answer = get_llm_response(prompt)
    
    save_message(request.session_id, "user", request.question)
    save_message(request.session_id, "assistant", answer)
    
    return {
        "question": request.question,
        "answer": answer,
        "session_id": request.session_id
    }