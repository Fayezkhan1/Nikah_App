from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        self.active_connections: dict[str, dict[str, WebSocket]] = {}

    async def connect(self, conversation_id: str, user_id: str, websocket: WebSocket):
        await websocket.accept()
        if conversation_id not in self.active_connections:
            self.active_connections[conversation_id] = {}
        self.active_connections[conversation_id][user_id] = websocket

    def disconnect(self, conversation_id: str, user_id: str):
        if conversation_id in self.active_connections:
            self.active_connections[conversation_id].pop(user_id, None)
            if not self.active_connections[conversation_id]:
                del self.active_connections[conversation_id]

    async def send_to_conversation(self, conversation_id: str, sender_id: str, data: dict):
        connections = self.active_connections.get(conversation_id, {})
        for user_id, websocket in connections.items():
            if user_id != sender_id:
                await websocket.send_json(data)


manager = ConnectionManager()
