# LangGraph Gemini Tool Agent

A small Express API that uses LangGraph and Google Gemini. The graph connects
an agent node to tools and routes tool requests back to the model for a final
response.

## Features

- Gemini chat model integration
- LangGraph stateful message graph
- Automatic tool routing
- Addition tool
- Simulated email tool
- JSON `POST /chat` endpoint

## Requirements

- Node.js 20 or newer
- A Google AI API key

## Setup

From this directory:

```bash
npm install
cp .env.example .env
```

Set `GOOGLE_API_KEY` in `.env`. Keep `.env` private; it is excluded by Git.

## Run

```bash
npm run dev
```

For a normal process:

```bash
npm start
```

The server listens on port `8000` by default. Set `PORT` in `.env` to use a
different port.

## API

Send a prompt:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"prompt":"What is 146 plus 254?"}'
```

Example response:

```json
{
  "answer": "146 plus 254 is 400."
}
```

Try a simulated email action with:

```text
Send an email to user@example.com with the content: Meeting starts at 10 AM.
```

The email tool only creates a confirmation response; it does not send real
email.
