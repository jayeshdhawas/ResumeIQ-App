from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings


MODEL_NAME = "gemini-embedding-001"
ENV_FILE = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=ENV_FILE)


class EmbeddingConfigurationError(Exception):
    """Raised when the embedding provider is not configured."""


@lru_cache(maxsize=1)
def get_embedding_client() -> GoogleGenerativeAIEmbeddings:
    """Create and cache the LangChain embedding client once."""
    import os

    api_key = os.getenv("GOOGLE_API_KEY", "").strip()
    if not api_key:
        raise EmbeddingConfigurationError(
            "GOOGLE_API_KEY is missing from backend/.env."
        )

    return GoogleGenerativeAIEmbeddings(
        model=MODEL_NAME,
        google_api_key=api_key,
    )


def embed_text(text: str) -> list[float]:
    """Generate one hosted embedding vector for a non-empty text value."""
    if not text.strip():
        raise ValueError("Text must not be empty.")

    return get_embedding_client().embed_query(text.strip())
