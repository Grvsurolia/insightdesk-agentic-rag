from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

PERSIST_DIR = "chroma_db"


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma(
    persist_directory=PERSIST_DIR,
    embedding_function=embeddings
)


def retrieve_documents(query: str, k: int = 5):

    results = vectorstore.similarity_search_with_relevance_scores(
        query,
        k=10
    )

    docs = []

    for doc, score in results:
        docs.append(
            {
                "content": doc.page_content,
                "source": doc.metadata.get("source"),
                "type": doc.metadata.get("type"),
                "score": float(score),
            }
        )

    docs.sort(
        key=lambda x: (
            x["type"] != "article",
            -x["score"]
        )
    )

    return docs[:k]