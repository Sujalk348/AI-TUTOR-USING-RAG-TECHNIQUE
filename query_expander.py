def expand_query(query: str, intent: str) -> str:
    q = query.lower()

    if intent == "definition" or intent == "fact":        
        return f"{query} technical concept explanation detailed meaning"

    if intent == "explanation":
        return f"{query} how it works underlying mechanism detailed explanation"
        
    if intent == "importance":
        return f"importance benefits advantages why use {query}"
        
    if intent == "steps":
        return f"how to steps procedure tutorial {query}"
        
    return f"{query} detailed concept"