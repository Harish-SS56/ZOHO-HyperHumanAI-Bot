# HyperHuman AI — Zoho Cliq Digital Clone Engine

A complete, production-ready Python backend that acts as an AI "digital clone" for a Zoho Cliq user.

## Features

- **Pluggable LLM Engine**: Support for OpenRouter, HuggingFace, and Local LLMs (Ollama).
- **Decision Engine**: Determines actions (Reply, Task, Escalate) based on Persona and context.
- **Memory System**: Stores conversation history and insights.
- **Task Management**: Auto-creates commitments/tasks from chat.
- **Zoho Integration**: Webhook handling and message sending.
- **Frontend API**: Manage Persona, Drafts, and Tasks.

## Setup

### Prerequisites

- Docker & Docker Compose
- Python 3.10+ (for local dev)

### Configuration

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Edit `.env` with your credentials:
   - Choose `LLM_PROVIDER` (`openrouter`, `huggingface`, or `local`).
   - Set the corresponding API keys.
   - Set `ZOHO_BOT_TOKEN` and `WEBHOOK_SECRET`.
   - Set `WIDGET_API_TOKEN` for securing frontend APIs.

### Running with Docker

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`.

### Running Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start PostgreSQL (or use the docker-compose db service).
3. Run the app:
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

- `POST /cliq/webhook`: Receives Zoho Cliq events.
- `GET /health`: Health check.
- `GET/POST /api/{user_id}/persona`: Manage user persona.
- `GET /api/{user_id}/drafts`: List pending drafts.
- `POST /api/drafts/{id}/approve`: Send a draft.
- `GET /api/{user_id}/tasks`: List open tasks.
- `POST /api/tasks/{id}/done`: Mark task as done.

## Zoho Configuration

1. Go to Zoho Cliq Developer Console.
2. Create a Bot or Incoming Webhook.
3. Set the POST URL to `https://<your-public-domain>/cliq/webhook`.
   - Use `ngrok http 8000` for local testing.
4. Configure the webhook to send the expected JSON payload.
5. Set the `WEBHOOK_SECRET` in `.env` to match your Zoho configuration (or use a custom header `X-ZOHO-SECRET`).

## Project Structure

- `backend/main.py`: App entry point.
- `backend/llm.py`: LLM client implementations.
- `backend/decision_engine.py`: Core logic for actions.
- `backend/models.py`: Database schema.
- `backend/routers_*.py`: API route handlers.
