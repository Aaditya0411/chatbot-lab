import requests

url = "http://localhost:11434/api/chat"


payload = {
    "model": "qwen2.5:3b",
    "messages": [],
    "stream": False,
    "system": "You are a helpful assistant. Always reply in simple Hinglish. Carefully use the conversation history to answer questions about previous messages.",
}


store_message = []

while True:
    user_input = input("\nYou : ")

    if not user_input.strip():
        continue

    if user_input.lower() in ["exit", "close conversation", "end chat"]:
        print("Chatbot Closed!")
        break

    store_message.append({
        "role": "user",
        "content": user_input,
    })

    # Remove old messages while retaining the latest six.
    if len(store_message) > 6:
        del store_message[:-6]

    payload["messages"] = store_message

    print("Total Messages:", len(store_message))

    response = requests.post(url, json=payload)
    response.raise_for_status()

    data = response.json()
    ai_reply = data["message"]["content"]

    print("Qwen:", ai_reply)

    store_message.append({
        "role": "assistant",
        "content": ai_reply,
    })

    input_tokens = data.get("prompt_eval_count", 0)
    output_tokens = data.get("eval_count", 0)

    print("\nInput Tokens:", input_tokens)
    print("Output Tokens:", output_tokens)
    print("Total Tokens:", input_tokens + output_tokens)
