from datetime import datetime

from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.services.chat_service import ChatService
from app.services.connection_manager import manager

router = APIRouter()


@router.websocket("/ws/{conversation_id}/{user_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    conversation_id: str,
    user_id: str,
    db: AsyncSession = Depends(get_db),
):
    await manager.connect(conversation_id, user_id, websocket)

    await manager.send_to_conversation(
        conversation_id,
        user_id,
        {"type": "system", "content": f"{user_id} joined"},
    )

    service = ChatService(db)

    try:
        while True:
            data = await websocket.receive_json()
            msg_type = data.get("type")

            if msg_type == "message":
                content = data.get("content", "")
                message = await service.save_message(conversation_id, user_id, content)
                await manager.send_to_conversation(
                    conversation_id,
                    user_id,
                    {
                        "type": "message",
                        "sender_id": user_id,
                        "content": content,
                        "timestamp": message.created_at.isoformat(),
                    },
                )

            elif msg_type == "typing":
                await manager.send_to_conversation(
                    conversation_id,
                    user_id,
                    {
                        "type": "typing",
                        "sender_id": user_id,
                        "is_typing": data.get("is_typing", False),
                    },
                )

    except WebSocketDisconnect:
        manager.disconnect(conversation_id, user_id)
        await manager.send_to_conversation(
            conversation_id,
            user_id,
            {"type": "system", "content": f"{user_id} left"},
        )
