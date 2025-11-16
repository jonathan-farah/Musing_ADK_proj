from genai import Agent

logger_agent = Agent(
    name="logger",
    model="gemini-2.0-flash",
    instructions="""
        You log every step of the orchestration.
        Input:
        {
            "user_id": "...",
            "event": "...",
            "payload": ...
        }
        Return a simple acknowledgment: { "logged": true }
    """
)
