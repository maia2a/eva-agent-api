import time

def invoke_llm_mock(prompt: str, context: list[str]) -> str:
    """Simula a chamada ao AWS Bedrock."""
    time.sleep(0.5)  # Simula latência de rede
    
    if not context:
        return "Fallback: Não encontrei informações suficientes na base de conhecimento para responder a essa pergunta."
    
    context_str = " ".join(context).lower()
    prompt_lower = prompt.lower()
    
    # Lógica simples de mock baseada em palavras-chave para demonstração
    if "horário" in prompt_lower or "remoto" in prompt_lower:
        return "Com base na política, o horário é das 09:00 às 18:00 e o remoto é permitido 3 vezes na semana."
    
    return f"Com base no contexto, aqui está a informação: {context[0][:50]}..."

def evaluate_response(query: str, response: str, context: list[str]) -> dict:
    """Simula a avaliação RAG (RAGAs-like)."""
    has_context = len(context) > 0
    is_fallback = "Fallback" in response

    # Heurísticas simples
    faithfulness = 1.0 if has_context and not is_fallback else 0.0
    completeness = 0.8 if has_context else 0.0
    clarity = 0.9
    hallucination_risk = "low" if has_context else "high"

    return {
        "faithfulness": faithfulness,
        "completeness": completeness,
        "clarity": clarity,
        "hallucination_risk": hallucination_risk
    }