import asyncio

import websockets

async def client():
    url = "ws://localhost:8765"
    async with websockets.connect(url) as websocket:
        message = f"Привет мужик"
        print(f"привет: {message}")
        await websocket.send(message)
        for _ in range(5):
            response = await websocket.recv()
            print(f"ответ от сервера: {response}")


asyncio.run(client())