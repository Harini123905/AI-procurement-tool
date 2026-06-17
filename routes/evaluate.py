from fastapi import APIRouter
from pydantic import BaseModel
from llm_helper import get_llm_response

router = APIRouter()

class EvaluateRequest(BaseModel):
    question: str
    expected_answer: str
    actual_answer: str

@router.post("/evaluate")
async def evaluate(request: EvaluateRequest):
    prompt = f"""
    Evaluate this AI answer and give scores from 0 to 1:
    
    Question: {request.question}
    Expected Answer: {request.expected_answer}
    Actual Answer: {request.actual_answer}
    
    Respond in this exact format:
    Precision: 0.X
    Recall: 0.X
    Relevancy: 0.X
    Hallucination: 0.X
    Feedback: your feedback here
    """
    
    eval_text = get_llm_response(prompt)
    
    lines = eval_text.strip().split("\n")
    scores = {}
    feedback = ""
    
    for line in lines:
        if "Precision:" in line:
            scores["precision"] = float(line.split(":")[1].strip())
        elif "Recall:" in line:
            scores["recall"] = float(line.split(":")[1].strip())
        elif "Relevancy:" in line:
            scores["relevancy"] = float(line.split(":")[1].strip())
        elif "Hallucination:" in line:
            scores["hallucination"] = float(line.split(":")[1].strip())
        elif "Feedback:" in line:
            feedback = line.split(":", 1)[1].strip()
    
    return {
        "question": request.question,
        "scores": scores,
        "feedback": feedback
    }