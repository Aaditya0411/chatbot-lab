# LangChain Agent API

A small Express API that uses a Gemini model through LangChain and demonstrates
agent tools for addition and a simulated email action.

## Requirements

- Node.js 20 or newer
- A Google AI API key

## Setup

From this directory, install dependencies and create a local environment file:

```bash
npm install
cp .env.example .env
```

Set `GOOGLE_API_KEY` in `.env` to your Google AI API key. Keep `.env` private;
it is excluded from Git.

## Run

Start the development server with automatic restarts:

```bash
npm run dev
```

Or start it normally:

```bash
npm start
```

The server listens on port `8000` by default. Set `PORT` in `.env` to use a
different port.

## API

Send a JSON request to `POST /chat`:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"prompt":"What is 3 plus 4?"}'
```

The response contains the agent's final answer:

```json
{
  "answer": "7"
}
```

The `addition_tool` calculates the sum of two numbers. The `email_send_tool`
is a demonstration only: it returns a confirmation message but does not send
email.
