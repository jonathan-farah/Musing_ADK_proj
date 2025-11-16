from fastapi import FastAPI
from pydantic import BaseModel
from orchestrator import orchestrator
import uuid

app = FastAPI()

class UserMessage(BaseModel):
    user_id: str | None = None
    message: str

@app.post("/chat")
async def chat(msg: UserMessage):
    user_id = msg.user_id or str(uuid.uuid4())

    response = orchestrator.run(
        inputs={"user_id": user_id, "message": msg.message},
        output_type="json"
    )

    return {
        "user_id": user_id,
        "response": response
    }
