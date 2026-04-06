from fastapi import FastAPI, WebSocket
import asyncio
from scanner import scan_network

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Network Scanner Running"}

@app.get("/scan")
def get_scan():
    return scan_network()


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("🔥 WebSocket Connected")

    while True:
        data = scan_network()
        print("📡 Sending:", data)

        await websocket.send_json(data)
        await asyncio.sleep(5)