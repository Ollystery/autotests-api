import httpx


login_payload = {
    "email": "u@user.us",
    "password": "user"
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
login_response_data = login_response.json()
print("login response", login_response_data)
print("status code", login_response.status_code)

client=httpx.Client(
    base_url="http://localhost:8000",
    timeout=100,
    headers={"Authorization": f"Bearer {login_response_data['token']['accessToken']}"}
)



get_user_me_response = client.get("/api/v1/users/me")
get_user_me_response_data = get_user_me_response.json()
print("User data:",get_user_me_response_data)