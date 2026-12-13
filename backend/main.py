from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from starlette.concurrency import run_in_threadpool

import pymupdf

from services.resume_parser import extract_resume_text
from services.embedding_service import (
    EmbeddingConfigurationError,
    embed_text,
)
from services.vector_store import (
    add_documents,
    has_documents,
    search_documents,
)
from services.resume_ingestion import ingest_resume, store_resume_text
from services.llm_service import LLMConfigurationError, generate_insights
from services.skill_extractor import extract_skills
from services.scoring_service import calculate_overall_score, semantic_score


MAX_RESUME_SIZE = 5 * 1024 * 1024


app = FastAPI(
    title="ResumeIQ Backend",
    description="Backend foundation for ResumeIQ.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "ResumeIQ backend is running"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}


class EmbeddingTestRequest(BaseModel):
    resume_text: str
    job_description: str


class VectorSearchTestRequest(BaseModel):
    query: str
    documents: list[str]


class ResumeMatchRequest(BaseModel):
    resume_id: str
    job_description: str


def validate_resume_upload(filename: str, content_type: str | None, file_bytes: bytes) -> None:
    is_pdf = content_type == "application/pdf" or filename.lower().endswith(".pdf")
    if not is_pdf:
        raise HTTPException(status_code=400, detail="The uploaded file must be a PDF.")
    if not file_bytes:
        raise HTTPException(status_code=400, detail="The uploaded PDF is empty.")
    if len(file_bytes) > MAX_RESUME_SIZE:
        raise HTTPException(status_code=413, detail="The uploaded PDF must be 5MB or smaller.")


@app.post("/api/embeddings/test")
async def test_embeddings(request: EmbeddingTestRequest) -> dict[str, int]:
    if not request.resume_text.strip():
        raise HTTPException(status_code=400, detail="resume_text must not be empty.")
    if not request.job_description.strip():
        raise HTTPException(status_code=400, detail="job_description must not be empty.")

    try:
        resume_vector, job_vector = await run_in_threadpool(
            lambda: (embed_text(request.resume_text), embed_text(request.job_description))
        )
    except EmbeddingConfigurationError as error:
        raise HTTPException(status_code=503, detail=str(error))
    except Exception:
        raise HTTPException(status_code=502, detail="The embedding provider request failed.")

    return {
        "resume_vector_dimension": len(resume_vector),
        "job_description_vector_dimension": len(job_vector),
    }


@app.post("/api/vector-search/test")
async def test_vector_search(
    request: VectorSearchTestRequest,
) -> dict[str, object]:
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="query must not be empty.")
    if not request.documents:
        raise HTTPException(status_code=400, detail="documents must not be empty.")
    if any(not document.strip() for document in request.documents):
        raise HTTPException(status_code=400, detail="documents must not contain empty text.")

    try:
        document_ids = await run_in_threadpool(add_documents, request.documents)
        results = await run_in_threadpool(search_documents, request.query, 3)
    except EmbeddingConfigurationError as error:
        raise HTTPException(status_code=503, detail=str(error))
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception:
        raise HTTPException(status_code=500, detail="The vector search operation failed.")

    return {
        "stored_document_count": len(document_ids),
        "results": results,
    }


@app.post("/api/resume/ingest")
async def ingest_resume_endpoint(file: UploadFile = File(...)) -> dict[str, object]:
    filename = file.filename or "resume.pdf"
    is_pdf = file.content_type == "application/pdf" or filename.lower().endswith(".pdf")
    if not is_pdf:
        raise HTTPException(status_code=400, detail="The uploaded file must be a PDF.")

    file_bytes = await file.read()
    if not file_bytes:
        raise HTTPException(status_code=400, detail="The uploaded PDF is empty.")
    if len(file_bytes) > MAX_RESUME_SIZE:
        raise HTTPException(status_code=413, detail="The uploaded PDF must be 5MB or smaller.")

    try:
        return await run_in_threadpool(ingest_resume, file_bytes, filename)
    except (pymupdf.FileDataError, ValueError) as error:
        raise HTTPException(status_code=400, detail=str(error))
    except EmbeddingConfigurationError as error:
        raise HTTPException(status_code=503, detail=str(error))
    except Exception:
        raise HTTPException(status_code=500, detail="Could not ingest the resume.")


@app.post("/api/resume/match")
async def match_resume(request: ResumeMatchRequest) -> dict[str, object]:
    resume_id = request.resume_id.strip()
    job_description = request.job_description.strip()
    if not resume_id:
        raise HTTPException(status_code=400, detail="resume_id must not be empty.")
    if not job_description:
        raise HTTPException(status_code=400, detail="job_description must not be empty.")

    try:
        resume_exists = await run_in_threadpool(
            has_documents,
            {"resume_id": resume_id},
        )
        if not resume_exists:
            raise HTTPException(status_code=404, detail="Resume ID was not found.")

        results = await run_in_threadpool(
            search_documents,
            job_description,
            5,
            {"resume_id": resume_id},
        )
    except HTTPException:
        raise
    except EmbeddingConfigurationError as error:
        raise HTTPException(status_code=503, detail=str(error))
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception:
        raise HTTPException(status_code=500, detail="Could not match the job description.")

    if not results:
        raise HTTPException(status_code=404, detail="No stored resume chunks were found.")

    scores = [max(0.0, min(100.0, (1 - result["distance"] / 2) * 100)) for result in results]
    return {
        "resume_id": resume_id,
        "semantic_score": round(max(scores)),
        "matched_context": [
            {
                "text": result["document"],
                "distance": result["distance"],
                "metadata": result["metadata"],
            }
            for result in results
        ],
    }


@app.post("/api/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...),
) -> dict[str, object]:
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="job_description must not be empty.")

    filename = file.filename or "resume.pdf"
    file_bytes = await file.read()
    validate_resume_upload(filename, file.content_type, file_bytes)

    try:
        resume_text, page_count = extract_resume_text(file_bytes)
        if not resume_text.strip():
            raise HTTPException(status_code=400, detail="The resume does not contain extractable text.")

        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)
        resume_skill_set = set(resume_skills)
        matched_skills = [skill for skill in job_skills if skill in resume_skill_set]
        missing_skills = [skill for skill in job_skills if skill not in resume_skill_set]
        skill_score = round((len(matched_skills) / len(job_skills)) * 100) if job_skills else 0

        resume_vector, job_vector = await run_in_threadpool(
            lambda: (embed_text(resume_text), embed_text(job_description))
        )
        semantic_match = semantic_score(resume_vector, job_vector)
        skill_overall = calculate_overall_score(skill_score, semantic_match)

        stored_resume = await run_in_threadpool(
            store_resume_text,
            resume_text,
            filename,
            page_count,
        )
        retrieved_chunks = await run_in_threadpool(
            search_documents,
            job_description,
            5,
            {"resume_id": stored_resume["resume_id"]},
        )
        ai_insights = await run_in_threadpool(
            generate_insights,
            resume_text,
            job_description,
            [result["document"] for result in retrieved_chunks],
            matched_skills,
            missing_skills,
            skill_overall,
        )
    except HTTPException:
        raise
    except (pymupdf.FileDataError, ValueError) as error:
        raise HTTPException(status_code=400, detail=str(error))
    except (EmbeddingConfigurationError, LLMConfigurationError) as error:
        raise HTTPException(status_code=503, detail=str(error))
    except Exception:
        raise HTTPException(status_code=500, detail="Could not analyze the resume.")

    return {
        "resume": {"filename": filename, "page_count": page_count, "skills": resume_skills},
        "job_description": {"skills": job_skills},
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "scores": {
            "skill_match": skill_score,
            "semantic_match": semantic_match,
            "overall": skill_overall,
        },
        "resume_id": stored_resume["resume_id"],
        "ai_insights": ai_insights,
    }


@app.post("/api/resume/extract")
async def extract_resume(file: UploadFile = File(...)) -> dict[str, str | int]:
    filename = file.filename or "resume.pdf"
    is_pdf = file.content_type == "application/pdf" or filename.lower().endswith(".pdf")
    if not is_pdf:
        raise HTTPException(status_code=400, detail="The uploaded file must be a PDF.")

    file_bytes = await file.read()
    if not file_bytes:
        raise HTTPException(status_code=400, detail="The uploaded PDF is empty.")
    if len(file_bytes) > MAX_RESUME_SIZE:
        raise HTTPException(status_code=413, detail="The uploaded PDF must be 5MB or smaller.")

    try:
        extracted_text, page_count = extract_resume_text(file_bytes)
    except (pymupdf.FileDataError, ValueError):
        raise HTTPException(status_code=400, detail="The uploaded file is not a valid PDF.")
    except Exception:
        raise HTTPException(status_code=500, detail="Could not extract text from the PDF.")

    return {
        "filename": filename,
        "page_count": page_count,
        "extracted_text": extracted_text,
    }
