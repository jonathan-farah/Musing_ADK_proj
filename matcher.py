from genai import Agent

matching_agent = Agent(
    name="matcher",
    model="gemini-2.0-flash",
    instructions="""
        You decide what task to perform next.
        Inputs:
        {
            "intent": "...",
            "entities": [...],
            "context": ...
        }
        Output:
        {
            "route": "memory_store" | "memory_retrieve" | "knowledge_graph" | "answer"
        }
    """
)
