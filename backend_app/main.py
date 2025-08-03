from fastapi import FastAPI
from models_handlers.message_handler import *
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()


origins = [
    "http://localhost:5173",  # Vite
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

message_handler = MessageHandler()

@app.get("/messages", response_model=list[Message])
async def get_messages():
    messages = message_handler.get_messages()
    return messages