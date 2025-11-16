from genai import Agent

knowledge_graph_agent = Agent(
    name="knowledge_graph",
    model="gemini-2.0-pro",
    instructions="""
        You maintain a simple knowledge graph in JSON form.
        On each call, you receive:
        {
            "user_id": "...",
            "message": "...",
            "entities": [...],
            "relationships": [...]
        }

        Task:
        1. Extract entities and relationships from the message.
        2. Update the knowledge graph with new info (store them in memory via Memory Agent).
        3. Return enriched context:
            {
                "extracted_entities": [...],
                "relationships": [...],
                "graph_update": {...}
            }
    """
)
