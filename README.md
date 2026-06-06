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

## API

GET /health

POST /process

GET /articles/{id}