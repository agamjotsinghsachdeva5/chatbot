from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Literal
from chatbot_v3 import model,tool_map
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.messages import AIMessage,HumanMessage,ToolMessage

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500"
    ],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

class ChatMessage(BaseModel):
    role : Literal["user","assistant"]
    message : str

class ChatStructure(BaseModel):
    message_history : list[ChatMessage]

@app.get("/")
def home():
    return {"message":"Welcome to the Chatbot"}

@app.post("/chat")
def chat(request : ChatStructure) -> StreamingResponse:
    chat_history=[]
  
    for message in request.message_history:
        if message.role=="user":
            chat_history.append(HumanMessage(content=message.message))
        else:
            chat_history.append(AIMessage(content=message.message))

    def generate_response():
        while True:
            response = None
            for chunk in model.stream(chat_history):
                response = chunk if response is None else response + chunk
                if isinstance(chunk.content, str) and chunk.content:
                    yield chunk.content

            if response is None or not response.tool_calls:
                break

            # Keep the assistant tool-call message before its matching results.
            chat_history.append(response)
            for call in response.tool_calls:
                tool_result = tool_map[call["name"]].invoke(call["args"])
                chat_history.append(
                    ToolMessage(
                        content=str(tool_result),
                        tool_call_id=call["id"],
                        name=call["name"],
                    )
                )

    return StreamingResponse(
        generate_response(),
        media_type="text/plain; charset=utf-8",
    )


