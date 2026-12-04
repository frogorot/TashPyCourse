import requests

url = "http://127.0.0.1:9931/api/chat"
payload = {
    #"model": "llama3.2",
    "prompt": "Чем отличаются списковые включения и генераторы в Python?",
    "stream": False,
}

response = requests.post(url, json=payload)
response.raise_for_status()
data = response.json()
print(data)