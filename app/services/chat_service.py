from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.conversation_repository import ConversationRepository
from app.repositories.message_repository import MessageRepository
from app.models.conversation import Conversation
from app.models.message import Message


class ChatService:
    def __init__(self, db: AsyncSession):
        self.conversation_repo = ConversationRepository(db)
        self.message_repo = MessageRepository(db)

    async def get_or_create_conversation(self, user1_id: str, user2_id: str) -> Conversation:
        conversation = await self.conversation_repo.get_by_participants(user1_id, user2_id)
        if conversation:
            return conversation
        return await self.conversation_repo.create(user1_id, user2_id)

    async def save_message(self, conversation_id: str, sender_id: str, content: str) -> Message:
        return await self.message_repo.create(conversation_id, sender_id, content)

    async def get_messages(self, conversation_id: str, limit: int = 50) -> list[Message]:
        return await self.message_repo.get_by_conversation_id(conversation_id, limit)
