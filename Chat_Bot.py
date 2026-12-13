import requests


url = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:3b",
    "messages": [],
    "stream": False,
}

store_message = []

while True:
    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "close conversation", "end chat"]:
        print("Chatbot Closed!")
        break

    store_message.append({
        "role": "user",
        "content": user_input,
    })

    payload["messages"] = store_message

    response = requests.post(url, json=payload)
    response.raise_for_status()

    data = response.json()
    ai_reply = data["message"]["content"]

    print("Qwen:", ai_reply)

    store_message.append({
        "role": "assistant",
        "content": ai_reply,
    })
