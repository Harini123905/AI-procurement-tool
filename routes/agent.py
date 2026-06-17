from fastapi import APIRouter
from pydantic import BaseModel
from agents.research_agent import ResearchAgent
from agents.decision_agent import DecisionAgent
from tools.summarizer import summarize_contract
from tools.risk_analyzer import analyze_risk
from memory.memory_store import save_message

router = APIRouter()

research_agent = ResearchAgent()
decision_agent = DecisionAgent()

class AgentRequest(BaseModel):
    task: str
    session_id: str = "default"

@router.post("/agent/run")
async def run_agent(request: AgentRequest):
    """Run the multi agent workflow"""
    
    thoughts = []
    
    # Step 1 - Research Agent
    thoughts.append({
        "agent": "Research Agent",
        "action": "Searching documents and web",
        "status": "running"
    })
    
    research_data = research_agent.research(request.task)
    
    thoughts[0]["status"] = "completed"
    
    # Step 2 - Check if summarization needed
    if any(word in request.task.lower() for word in ["summarize", "summary", "summarise"]):
        thoughts.append({
            "agent": "Summarizer Tool",
            "action": "Summarising contract",
            "status": "running"
        })
        summary = summarize_contract(
            research_data.get("document_results", "")
        )
        research_data["summary"] = summary
        thoughts[1]["status"] = "completed"
    
    # Step 3 - Check if risk analysis needed
    if any(word in request.task.lower() for word in ["risk", "analyze", "analyse"]):
        thoughts.append({
            "agent": "Risk Analyzer Tool",
            "action": "Analysing risks",
            "status": "running"
        })
        risk = analyze_risk(
            research_data.get("document_results", "")
        )
        research_data["risk_analysis"] = risk
        thoughts[-1]["status"] = "completed"
    
    # Step 4 - Decision Agent
    thoughts.append({
        "agent": "Decision Agent",
        "action": "Making final decision",
        "status": "running"
    })
    
    final_answer = decision_agent.decide(request.task, research_data)
    thoughts[-1]["status"] = "completed"
    
    # Save to memory
    save_message(request.session_id, "user", request.task)
    save_message(request.session_id, "assistant", final_answer)
    
    return {
        "task": request.task,
        "thoughts": thoughts,
        "result": final_answer,
        "session_id": request.session_id
    }