from uuid import uuid4

from langchain_text_splitters import RecursiveCharacterTextSplitter

from services.resume_parser import extract_resume_text
from services.vector_store import add_documents


TEXT_SPLITTER = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
    separators=["\n\n", "\n", ". ", " ", ""],
)


def store_resume_text(resume_text: str, filename: str, page_count: int) -> dict[str, object]:
    """Chunk and store already-extracted resume text in ChromaDB."""
    if not resume_text.strip():
        raise ValueError("The resume does not contain extractable text.")
    chunks = TEXT_SPLITTER.split_text(resume_text)
    resume_id = str(uuid4())
    metadata = [
        {
            "document_type": "resume",
            "filename": filename,
            "resume_id": resume_id,
            "chunk_index": str(index),
        }
        for index in range(len(chunks))
    ]
    chunk_ids = [f"{resume_id}:{index}" for index in range(len(chunks))]
    add_documents(chunks, metadata=metadata, ids=chunk_ids)

    return {
        "resume_id": resume_id,
        "filename": filename,
        "page_count": page_count,
        "chunk_count": len(chunks),
        "status": "stored",
    }


def ingest_resume(file_bytes: bytes, filename: str) -> dict[str, object]:
    """Extract, chunk, and store a resume PDF in ChromaDB."""
    resume_text, page_count = extract_resume_text(file_bytes)
    return store_resume_text(resume_text, filename, page_count)
