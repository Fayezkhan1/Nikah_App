from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.conversation import ConversationCreate, ConversationResponse
from app.schemas.message import MessageResponse
from app.services.chat_service import ChatService

router = APIRouter(prefix="/conversations", tags=["chat"])


@router.post("", response_model=ConversationResponse)
async def create_conversation(data: ConversationCreate, db: AsyncSession = Depends(get_db)):
    service = ChatService(db)
    conversation = await service.get_or_create_conversation(data.user1_id, data.user2_id)
    return conversation


@router.get("/{conversation_id}/messages", response_model=list[MessageResponse])
async def get_messages(conversation_id: str, db: AsyncSession = Depends(get_db)):
    service = ChatService(db)
    messages = await service.get_messages(conversation_id)
    return messages
