# main.py
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to connect (if using React, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change in production
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store active connections
active_connections = []

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: int):
    await websocket.accept()
    active_connections.append(websocket)
    print(f"Client #{client_id} connected")

    try:
        while True:
            # Receive message from this client
            data = await websocket.receive_text()
            print(f"Client #{client_id}: {data}")

            # Broadcast to all clients
            for conn in active_connections:
                if conn != websocket:
                    await conn.send_text(f"User {client_id}: {data}")

    except WebSocketDisconnect:
        active_connections.remove(websocket)
        print(f"Client #{client_id} disconnected")