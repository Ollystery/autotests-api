import asyncio

import websockets
from websockets import ServerConnection

async def send_message(websocket: ServerConnection):
    async for message in websocket:
        print(f"Получено сообщение: {message}")

        for index in range(5):
            await websocket.send(f"{index + 1} Сообщение пользователя: {message}")

async def main():
    server = await websockets.serve(send_message, "localhost", 8765)
    print(f"Вебсокет сервер запущен на ws://localhost:8765")
    await server.wait_closed()

asyncio.run(main())