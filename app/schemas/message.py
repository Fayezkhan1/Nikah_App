from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class MessageResponse(BaseModel):
    id: str
    conversation_id: str
    sender_id: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class WSMessageIn(BaseModel):
    type: str
    content: Optional[str] = None
    is_typing: Optional[bool] = None


class WSMessageOut(BaseModel):
    type: str
    sender_id: str
    content: Optional[str] = None
    is_typing: Optional[bool] = None
    timestamp: Optional[datetime] = None
