import requests

url = "http://localhost:11434/api/chat"

system_prompt = (
    "You are a helpful assistant. Always reply in simple Hinglish. "
    "Carefully use the conversation history to answer questions about previous messages."
)

payload = {
    "model": "qwen2.5:3b",
    "messages": [],
    "stream": False,
    "system": system_prompt,
    "options": {
        "num_ctx": 4096,
    },
}

store_message = []
conversation_summary = ""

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

    payload["messages"] = store_message
    payload["system"] = system_prompt
    if conversation_summary:
        payload["system"] += f"\n\nEarlier conversation summary: {conversation_summary}"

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

    if len(store_message) > 4:
        old_messages = store_message[:-2]

        summary_payload = {
            "model": "qwen2.5:3b",
            "messages": [
                {
                    "role": "system",
                    "content": "Summarize the conversation. Preserve important facts and user preferences. Keep it short.",
                },
                {
                    "role": "user",
                    "content": f"Previous summary: {conversation_summary}\n\nNew messages: {old_messages}",
                },
            ],
            "stream": False,
            "options": {
                "num_ctx": 4096,
            },
        }

        summary_response = requests.post(url, json=summary_payload)
        summary_response.raise_for_status()

        summary_data = summary_response.json()
        conversation_summary = summary_data["message"]["content"]
        store_message = store_message[-2:]

        print("\nUpdated Summary:", conversation_summary)

    input_tokens = data.get("prompt_eval_count", 0)
    output_tokens = data.get("eval_count", 0)

    print("\nInput Tokens:", input_tokens)
    print("Output Tokens:", output_tokens)
    print("Total Tokens:", input_tokens + output_tokens)
