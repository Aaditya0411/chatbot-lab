import requests


url = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:3b",
    "messages": [
        {
            "role": "user",
            "content": "Heyy Qwen, my name is Adi. Remember it next time.",
        }
    ],
    "stream": False,
}

response = requests.post(url, json=payload)
response.raise_for_status()

data = response.json()
ai_reply = data["message"]["content"]

print("First AI response:", ai_reply)

store_message = [
    payload["messages"][0],
    {
        "role": "assistant",
        "content": ai_reply,
    },
]

payload["messages"] = store_message + [
    {
        "role": "user",
        "content": "What is my name?",
    }
]

response = requests.post(url, json=payload)
response.raise_for_status()

second_ai_reply = response.json()["message"]["content"]
print("Second AI response:", second_ai_reply)

store_message.extend([
    {
        "role": "user",
        "content": "What is my name?",
    },
    {
        "role": "assistant",
        "content": second_ai_reply,
    },
    {
        "role": "user",
        "content": "What was my previous question?",
    },
])

payload["messages"] = store_message

response = requests.post(url, json=payload)
response.raise_for_status()

third_ai_reply = response.json()["message"]["content"]
print("Third AI response:", third_ai_reply)

store_message.append({
    "role": "assistant",
    "content": third_ai_reply,
})

print("Stored conversation:", store_message)

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Chatbot Closed!")
        break

    store_message.append({
        "role": "user",
        "content": user_input,
    })

    payload["messages"] = store_message

    response = requests.post(url, json=payload)
    response.raise_for_status()

    ai_reply = response.json()["message"]["content"]
    print("Qwen:", ai_reply)

    store_message.append({
        "role": "assistant",
        "content": ai_reply,
    })
