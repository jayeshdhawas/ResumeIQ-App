from functools import lru_cache
from pathlib import Path
from uuid import uuid4

from langchain_chroma import Chroma
from langchain_core.documents import Document

from services.embedding_service import get_embedding_client


CHROMA_DIRECTORY = Path(__file__).resolve().parents[1] / "chroma_data"
COLLECTION_NAME = "resumeiq_documents"


class VectorStoreError(Exception):
    """Raised when the vector store cannot complete an operation."""


@lru_cache(maxsize=1)
def get_vector_store() -> Chroma:
    """Return the cached persistent Chroma collection."""
    CHROMA_DIRECTORY.mkdir(parents=True, exist_ok=True)
    return Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIRECTORY),
        embedding_function=get_embedding_client(),
    )


def add_documents(
    texts: list[str],
    metadata: list[dict[str, str]] | None = None,
    ids: list[str] | None = None,
) -> list[str]:
    """Store text documents with generated or caller-provided unique IDs."""
    if not texts or any(not text.strip() for text in texts):
        raise ValueError("Documents must contain at least one non-empty text.")

    document_ids = ids or [str(uuid4()) for _ in texts]
    if len(document_ids) != len(texts):
        raise ValueError("Document IDs must match the number of documents.")
    if len(set(document_ids)) != len(document_ids):
        raise ValueError("Document IDs must be unique.")

    document_metadata = metadata or [{} for _ in texts]
    if len(document_metadata) != len(texts):
        raise ValueError("Document metadata must match the number of documents.")

    documents = [
        Document(page_content=text.strip(), metadata=item_metadata)
        for text, item_metadata in zip(texts, document_metadata)
    ]
    get_vector_store().add_documents(documents=documents, ids=document_ids)
    return document_ids


def search_documents(
    query: str,
    limit: int = 3,
    metadata_filter: dict[str, str] | None = None,
) -> list[dict[str, object]]:
    """Return the most relevant stored documents and their Chroma distances."""
    if not query.strip():
        raise ValueError("Query must not be empty.")
    if limit < 1:
        raise ValueError("Search limit must be greater than zero.")

    matches = get_vector_store().similarity_search_with_score(
        query.strip(),
        k=limit,
        filter=metadata_filter,
    )
    return [
        {
            "document": document.page_content,
            "metadata": document.metadata,
            "distance": float(distance),
        }
        for document, distance in matches
    ]


def has_documents(metadata_filter: dict[str, str]) -> bool:
    """Return whether the persistent collection contains matching metadata."""
    result = get_vector_store().get(where=metadata_filter, limit=1)
    return bool(result.get("ids"))
