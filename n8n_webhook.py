import requests
user_message = "Tell about you "

request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/296faf98-0d59-4613-a97a-f61d2d42a325"

response = requests.post(url, json=request_message)

print(response.status_code)

#print(response.text) 

print(response.json()[0]["output"])
# optional: see server response


