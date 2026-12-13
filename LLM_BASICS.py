import requests


url = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:3b",
    "messages": [
        {
            "role": "user",
            "content": "Explain LLM in simple Hinglish",
        }
    ],
    "stream": False,
}

response = requests.post(url, json=payload)
response.raise_for_status()

data = response.json()
print("AI Response:", data["message"]["content"])
