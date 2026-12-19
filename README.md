# Agentic AI

This repository contains two independent AI learning projects: Python chatbot
examples using [Ollama](https://ollama.com/) and a JavaScript agent API using
LangChain.

## Ollama Qwen Chatbot Lab

The Python examples progress from a basic API request to a continuous chat loop, conversation context, and token usage reporting.

## Examples

| File | Purpose |
| --- | --- |
| `LLM_BASICS.py` | Sends one basic prompt to an Ollama chat model. |
| `Context_Window.py` | Demonstrates how to preserve conversation history across API calls. |
| `Chat_Bot.py` | Runs an interactive chatbot in the terminal. |
| `token_Prac.py` | Reports input, output, and total token usage. |
| `Context_window_memory.py` | Keeps the latest six conversation messages in the context sent to Ollama. |
| `Context_window_management_original_chat_deletion_store.py` | Deletes older stored messages so only the latest six remain in memory. |
| `num_ctx.py` | Sets Ollama's context window to 4096 tokens and retains a rolling window of recent chat messages. |
| `Summary_Memory.py` | Summarizes older conversation messages and uses that summary to maintain context. |
| [`Langchain/`](Langchain/README.md) | Express API for a Gemini-powered LangChain agent with example tools. |
| [`langgraph/`](langgraph/README.md) | Express API for a Gemini agent graph that routes requests through LangGraph tools. |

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

Explore a rolling six-message context without deleting stored history:

```bash
python Context_window_memory.py
```

Explore context management that deletes older messages from stored history:

```bash
python Context_window_management_original_chat_deletion_store.py
```

Set an explicit model context size and keep a rolling history:

```bash
python num_ctx.py
```

Keep older conversation details through a periodically updated summary:

```bash
python Summary_Memory.py
```

Type `exit`, `close conversation`, or `end chat` in the chatbot scripts to stop them.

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
- `Context_window_memory.py` slices the stored history to the latest six messages for each request, but retains the full history in `store_message`.
- `Context_window_management_original_chat_deletion_store.py` deletes older entries from `store_message` and keeps at most six messages.
- `num_ctx.py` sets Ollama's `num_ctx` option to `4096` and removes older messages in pairs to bound the conversation history.
- `Summary_Memory.py` periodically summarizes older messages, retains the latest exchange, and includes the summary in subsequent system prompts.

## LangChain Agent

See [`Langchain/README.md`](Langchain/README.md) for setup instructions,
environment configuration, and API usage for the JavaScript agent project.

## LangGraph Agent

See [`langgraph/README.md`](langgraph/README.md) for setup instructions,
environment configuration, and API usage for the Gemini LangGraph tool agent.
