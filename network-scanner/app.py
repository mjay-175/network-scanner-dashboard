from fastapi import FastAPI, WebSocket
import asyncio
import nmap

app = FastAPI()

# simple scan function
def scan_network():
    nm = nmap.PortScanner()
    nm.scan(hosts="192.168.56.0/24", arguments='-sn')

    hosts = []
    for host in nm.all_hosts():
        hosts.append({
            "ip": host,
            "status": nm[host].state()
        })
    return hosts


@app.get("/")
def home():
    return {"message": "WebSocket Test Running"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("🔥 WebSocket CONNECTED")

    while True:
        data = scan_network()
        print("📡 Sending:", data)

        await websocket.send_json(data)
        await asyncio.sleep(5)