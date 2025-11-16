from genai import Orchestrator
from .conversational import conversational_agent
from .memory import memory_agent
from .matcher import matching_agent
from .knowledge_graph import knowledge_graph_agent
from .logger import logger_agent

def log_event(orchestrator, event, payload, user_id):
    orchestrator.call(logger_agent, {
        "event": event,
        "payload": payload,
        "user_id": user_id
    })

orchestrator = Orchestrator(
    name="main_orchestrator",
    model="gemini-2.0-pro",
    instructions="""
        You orchestrate multi-agent interactions.
    """,
    agents=[
        conversational_agent,
        memory_agent,
        matching_agent,
        knowledge_graph_agent,
        logger_agent
    ],
    routing_rules=[
        # A unique, powerful mechanism
        lambda inp: ("conversational", inp),
    ]
)

@orchestrator.postprocess
def do_orchestration(orchestrator, inp, first_output):
    user_id = inp["user_id"]

    log_event(orchestrator, "parsed_message", first_output, user_id)

    # Get memory using embedding
    message_embedding = orchestrator.embed(first_output["message"])
    mem = orchestrator.call(memory_agent, {
        "operation": "retrieve",
        "user_id": user_id,
        "embedding": message_embedding
    })

    log_event(orchestrator, "retrieved_memory", mem, user_id)

    # Decide route
    route = orchestrator.call(matching_agent, {
        "intent": first_output["intent"],
        "entities": first_output["entities"],
        "context": mem
    })

    log_event(orchestrator, "route_decision", route, user_id)

    if route["route"] == "knowledge_graph":
        kg = orchestrator.call(knowledge_graph_agent, {
            "user_id": user_id,
            "message": first_output["message"],
            "entities": first_output["entities"],
            "relationships": []
        })
        log_event(orchestrator, "knowledge_graph_update", kg, user_id)
        enriched = f"I updated your knowledge graph with: {kg}"
        final = enriched

    elif route["route"] == "memory_store":
        orchestrator.call(memory_agent, {
            "operation": "store",
            "user_id": user_id,
            "embedding": message_embedding,
            "text": first_output["message"]
        })
        log_event(orchestrator, "memory_store", first_output["message"], user_id)
        final = "Stored."

    elif route["route"] == "memory_retrieve":
        final = f"Here's what I found from your memory: {mem}"

    else:
        final = f"Here's my answer: {first_output['message']}"

    log_event(orchestrator, "final_response", final, user_id)
    return final
@orchestrator.preprocess
def preprocess_input(orchestrator, inp):
    return {
        "user_id": inp["user_id"],
        "message": inp["message"]
    }
