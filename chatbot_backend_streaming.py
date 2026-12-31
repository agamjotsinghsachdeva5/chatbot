from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from pydantic import Field
from typing import List,Annotated,Literal
from chatbot_v2 import model
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage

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
def chat(request : ChatStructure):
    chat_history=[]
    for message in request.message_history:
        if message.role=="user":
            chat_history.append(HumanMessage(content=message.message))
        else:
            chat_history.append(AIMessage(content=message.message))

    def generate_response():
        for chunk in model.stream(chat_history):
            yield chunk.content

    return StreamingResponse(
        generate_response(),
        media_type="text/plain; charset=utf-8"
    )


