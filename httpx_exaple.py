import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/todos")
print(response.json())
print(response.status_code)

data = {
    "title": "Новая задача",
    "completed": False,
    "userId": 1
}

response = httpx.post("https://jsonplaceholder.typicode.com/todos", json=data)

print(response.json())
print(response.status_code)

data = {"username": "user", "password": "123456"}
response = httpx.post("https://httpbin.org/post", data=data)

print(response.status_code)
print(response.json())

headers = {"Authorization": "Bearer 123456"}
response = httpx.get("https://httpbin.org/get", headers=headers)

print(response.json())
print(response.request.headers)

params = {"username": "userId: 1"}
response = httpx.get("https://jsonplaceholder.typicode.com/todos?", params=params)
print(response.json())
print(response.url)

file = {
    "file": (
        "example.txt",open("example.txt","rb"))
}
response = httpx.post("https://httpbin.org/post", files=file)
print(response.json())

with httpx.Client() as client:
    response1=client.get("https://jsonplaceholder.typicode.com/todos/1")
    response2=client.get("https://jsonplaceholder.typicode.com/todos/2")

print(response1.json())
print(response2.json())

client = httpx.Client(headers={"Authorization": "Bearer 123456"})
response = client.get("https://httpbin.org/get")
print(response.json())

try:
    response = httpx.get("https://jsonplaceholder.typicode.com/todosr")
    response.raise_for_status()
except httpx.HTTPError as e:
    print(f"Ошибка запроса {e}")

try:
    response = httpx.get("https://httpbin.org/delay/5",timeout=2)
except httpx.ReadTimeout:
    print(f"ошибка по таймауту")