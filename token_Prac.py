import requests


url = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:3b",
    "messages": [
        {
            "role": "user",
            "content": "Hi, I'm Aadi. Remember my name next time and explain Agentic AI with an example.",
        }
    ],
    "stream": False,
}

response = requests.post(url, json=payload)
response.raise_for_status()

data = response.json()

input_tokens = data["prompt_eval_count"]
output_tokens = data["eval_count"]

print("Status Code:", response.status_code)
print("Full Response:", data)
print("AI Response:", data["message"]["content"])
print("Input Tokens:", input_tokens)
print("Output Tokens:", output_tokens)
print("Total Tokens:", input_tokens + output_tokens)
