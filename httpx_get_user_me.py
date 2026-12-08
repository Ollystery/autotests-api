import httpx

login_payload = {
    "email": "u@user.us",
    "password": "user"
}


access_token_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
access_token_response_data = access_token_response.json()
print(access_token_response.status_code)

token_payload = access_token_response_data['token']['accessToken']
print(token_payload)

response_get_user_me = httpx.get("http://localhost:8000/api/v1/users/me", headers={"Authorization": f"Bearer {token_payload}"})
response_get_user_me_data = response_get_user_me.json()
print(response_get_user_me_data)
print(response_get_user_me.status_code)
