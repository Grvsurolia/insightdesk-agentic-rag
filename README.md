# InsightDesk

AI-powered customer support assistant using:

- FastAPI
- LangGraph
- ChromaDB
- RAG
- Pydantic
- Docker

## Features

- Intent Classification
- Knowledge Retrieval
- Grounded Answers
- Self Critique
- Safe Escalation

## Architecture

flowchart TD

A[Customer Query]

A --> B[Orchestrator]

B --> C[Intent Classifier]

C --> D[Knowledge Agent]

D --> E[ChromaDB]

E --> F[Answer Agent]

F --> G[Critic Agent]

G -->|High Confidence| H[Answer]

G -->|Low Confidence| I[Escalation Agent]

I --> J[Human Support]

## Setup

pip install -r requirements.txt

python generate_data.py

python app/rag/ingest.py

uvicorn app.main:app --reload

## API Endpointss

GET /health

POST /process

GET /articles/{id}

## API Usage

### 1. Health Check

Request:

```bash
curl http://localhost:8000/health
```

Response:

```json
{
  "status": "healthy"
}
```

---

### 2. Process Customer Query

Request:

```bash
curl -X POST http://localhost:8000/process \
-H "Content-Type: application/json" \
-d "{\"query\":\"How do I export my data?\"}"
```

Response:

```json
{
  "status": "answered",
  "answer": "Navigate to Settings > Data Export.",
  "citations": [
    "export_data.md"
  ]
}
```

---

### 3. Escalation Flow

Request:

```bash
curl -X POST http://localhost:8000/process \
-H "Content-Type: application/json" \
-d "{\"query\":\"Your product is garbage and I want to cancel.\"}"
```

Response:

```json
{
  "status": "escalated",
  "escalation": {
    "ticket_id": "ESC12345",
    "reason": "Low confidence or human intervention required"
  }
}
```

---

### 4. Retrieve Article

Request:

```bash
curl http://localhost:8000/articles/export_data.md
```

Response:

```json
{
  "article": "CloudFlow allows users to export workflow data..."
}
```

---

### Interactive API Documentation

Once the application is running, open:

```text
http://localhost:8000/docs
```

Swagger UI provides an interactive interface to test all endpoints directly from the browser.
