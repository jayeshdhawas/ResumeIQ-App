import pymupdf


def extract_resume_text(file_bytes: bytes) -> tuple[str, int]:
    """Extract combined text and page count from PDF bytes in memory."""
    with pymupdf.open(stream=file_bytes, filetype="pdf") as document:
        page_text = [page.get_text() for page in document]
        return "\n".join(page_text).strip(), len(document)
