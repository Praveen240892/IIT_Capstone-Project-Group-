import requests

user_message = "Hi Hello, how are you ?"

request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/2a476a49-041e-4a32-8df3-6445f5467d02"

response = requests.post(url, json=request_message)

print(response.status_code)
print(response.text)  # optional: see server response

