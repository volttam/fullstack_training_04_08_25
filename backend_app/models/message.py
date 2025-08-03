from pydantic import BaseModel

class Message(BaseModel):
    id: int
    name: str
    content: str
