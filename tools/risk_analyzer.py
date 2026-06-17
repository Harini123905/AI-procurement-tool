from llm_helper import get_llm_response

def analyze_risk(text: str) -> str:
    prompt = f"""
    Analyse this procurement contract for risks:
    
    1. Financial risks
    2. Legal risks
    3. Delivery risks
    4. Quality risks
    5. Overall risk level (Low/Medium/High)
    6. Recommendations
    
    Contract text:
    {text[:3000]}
    """
    return get_llm_response(prompt)