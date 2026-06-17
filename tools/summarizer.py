from llm_helper import get_llm_response

def summarize_contract(text: str) -> str:
    prompt = f"""
    Please summarise this procurement contract clearly:
    
    1. Parties involved
    2. Key terms and conditions
    3. Payment terms
    4. Delivery terms
    5. Important dates
    6. Risks or concerns
    
    Contract text:
    {text[:3000]}
    """
    return get_llm_response(prompt)