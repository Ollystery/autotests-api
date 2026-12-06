import asyncio

import websockets



async def client():
    url = "ws://localhost:8765"
    async with websockets.connect(url) as websocket:
        message = f"Привет"
        print(f"привет: {message}")
        await websocket.send(message)
        for _ in range(10):
            response = await websocket.recv()
            print(f"ответ от сервер: {response}")


asyncio.run(client())