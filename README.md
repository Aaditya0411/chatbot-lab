# Ollama Qwen Chatbot Lab

A beginner-friendly collection of Python examples for building local AI chatbot experiments with [Ollama](https://ollama.com/) and the Qwen 2.5 language model.

The examples progress from a basic API request to a continuous chat loop, conversation context, and token usage reporting.

## Examples

| File | Purpose |
| --- | --- |
| `LLM_BASICS.py` | Sends one basic prompt to an Ollama chat model. |
| `Context_Window.py` | Demonstrates how to preserve conversation history across API calls. |
| `Chat_Bot.py` | Runs an interactive chatbot in the terminal. |
| `token_Prac.py` | Reports input, output, and total token usage. |

## Requirements

- Python 3.9 or newer
- Ollama installed and running
- The `qwen2.5:3b` model
- The Python `requests` package

## Setup

1. Install Ollama and start it:

   ```bash
   ollama serve
   ```

2. Pull the model in another terminal:

   ```bash
   ollama pull qwen2.5:3b
   ```

3. Install the Python dependency:

   ```bash
   pip install -r requirements.txt
   ```

## Run

Start with the basic request:

```bash
python LLM_BASICS.py
```

Explore context memory:

```bash
python Context_Window.py
```

Track token usage:

```bash
python token_Prac.py
```

Start the interactive chatbot:

```bash
python Chat_Bot.py
```

Type `exit`, `close conversation`, or `end chat` in `Chat_Bot.py` to stop it.

## How It Works

Each script sends a JSON chat request to Ollama's local API at:

```text
http://localhost:11434/api/chat
```

Conversation history is represented by a list of message objects:

```python
{
    "role": "user",
    "content": "Hello"
}
```

The `assistant` role stores the model's previous replies. Reusing that history allows the model to answer follow-up questions with earlier context.

## Notes

- Ollama must remain running on port `11434`.
- These scripts use `stream: false`, so they wait for the complete response before printing it.
- Context is stored in memory only. It resets when the script ends.
