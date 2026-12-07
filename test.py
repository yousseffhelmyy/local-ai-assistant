import requests

url = "http://localhost:11434/api/generate"
payload = {
    "model": "qwen2.5-coder:7b",
    "prompt": "Write a Python function that checks if a number is prime",
    "stream": False
}

response = requests.post(url, json=payload, timeout=1200)
response.raise_for_status()
print(response.json()["response"])