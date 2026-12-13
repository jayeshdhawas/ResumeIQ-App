import os
from functools import lru_cache

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from services.embedding_service import ENV_FILE, EmbeddingConfigurationError


MODEL_NAME = "gemini-3.6-flash"


class AIInsights(BaseModel):
    summary: str = Field(description="A concise, evidence-based resume and job fit summary.")
    strengths: list[str] = Field(description="Strengths supported by the resume context.")
    weaknesses: list[str] = Field(description="Gaps or weaknesses supported by the resume and job description.")
    recommendations: list[str] = Field(description="Practical recommendations that never invent experience.")
    interview_questions: list[str] = Field(description="Relevant interview questions based on the resume and job description.")


class LLMConfigurationError(Exception):
    """Raised when Gemini LLM configuration is missing."""


@lru_cache(maxsize=1)
def get_llm() -> ChatGoogleGenerativeAI:
    """Create and cache the Gemini chat client once."""
    from dotenv import load_dotenv

    load_dotenv(dotenv_path=ENV_FILE)
    api_key = os.getenv("GOOGLE_API_KEY", "").strip()
    if not api_key:
        raise LLMConfigurationError("GOOGLE_API_KEY is missing from backend/.env.")

    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        google_api_key=api_key,
        temperature=0.2,
    ).with_structured_output(AIInsights)


def generate_insights(
    resume_text: str,
    job_description: str,
    retrieved_context: list[str],
    matched_skills: list[str],
    missing_skills: list[str],
    overall_score: int,
) -> dict[str, object]:
    """Generate grounded explanations from retrieved resume context."""
    if not resume_text.strip() or not job_description.strip():
        raise ValueError("Resume text and job description must not be empty.")

    context = "\n\n--- RESUME CHUNK ---\n".join(retrieved_context)
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are ResumeIQ, a careful resume coach. Use only the supplied resume context and job description. "
            "Never invent technologies, employers, achievements, metrics, or experience. If a recommendation depends "
            "on experience not shown, say the candidate should add it only if it is true. Return concise structured output.",
        ),
        (
            "human",
            "Resume context:\n{context}\n\nJob description:\n{job_description}\n\n"
            "Deterministic facts:\nMatched skills: {matched_skills}\nMissing skills: {missing_skills}\n"
            "Overall score: {overall_score}/100\n\n"
            "Provide a summary, evidence-based strengths and weaknesses, practical recommendations, and interview questions.",
        ),
    ])
    chain = prompt | get_llm()
    result = chain.invoke({
        "context": context,
        "job_description": job_description,
        "matched_skills": ", ".join(matched_skills) or "None",
        "missing_skills": ", ".join(missing_skills) or "None",
        "overall_score": overall_score,
    })
    return result.model_dump()
