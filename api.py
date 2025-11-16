from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from agents.orchestrator import orchestrator

app = FastAPI()
class UserMessage(BaseModel):
    user_id: str | None = None
    message: str
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(msg: UserMessage):
    user_id = msg.user_id

    def event_stream():
        for chunk in orchestrator.stream(
            {"user_id": user_id, "message": msg.message}
        ):
            yield f"data: {chunk}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
