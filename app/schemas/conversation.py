from datetime import datetime

from pydantic import BaseModel


class ConversationCreate(BaseModel):
    user1_id: str
    user2_id: str


class ConversationResponse(BaseModel):
    id: str
    user1_id: str
    user2_id: str
    created_at: datetime

    class Config:
        from_attributes = True
