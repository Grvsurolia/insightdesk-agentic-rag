from pathlib import Path
import json

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


DATA_DIR = Path("data")
PERSIST_DIR = "chroma_db"


def load_articles():
    documents = []

    for file in (DATA_DIR / "articles").glob("*.md"):
        content = file.read_text(encoding="utf-8")

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "source": file.name,
                    "type": "article"
                }
            )
        )

    return documents


def load_tickets():
    documents = []

    ticket_file = DATA_DIR / "tickets" / "resolved_tickets.json"

    with open(ticket_file, encoding="utf-8") as f:
        tickets = json.load(f)

    for ticket in tickets:
        text = f"""
Question:
{ticket['customer_question']}

Resolution:
{ticket['resolution']}
"""

        documents.append(
            Document(
                page_content=text,
                metadata={
                    "source": ticket["id"],
                    "type": "ticket"
                }
            )
        )

    return documents


def main():
    docs = []

    docs.extend(load_articles())
    docs.extend(load_tickets())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=PERSIST_DIR
    )

    print(f"Ingested {len(chunks)} chunks")


if __name__ == "__main__":
    main()