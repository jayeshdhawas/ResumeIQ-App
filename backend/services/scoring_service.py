import math


def cosine_similarity(first: list[float], second: list[float]) -> float:
    """Calculate cosine similarity without adding another numerical dependency."""
    if len(first) != len(second) or not first or not second:
        raise ValueError("Embedding vectors must be non-empty and the same length.")

    first_norm = math.sqrt(sum(value * value for value in first))
    second_norm = math.sqrt(sum(value * value for value in second))
    if first_norm == 0 or second_norm == 0:
        raise ValueError("Embedding vectors must not be zero vectors.")

    return sum(a * b for a, b in zip(first, second)) / (first_norm * second_norm)


def semantic_score(first: list[float], second: list[float]) -> int:
    """Convert cosine similarity from [-1, 1] to a 0-100 score."""
    similarity = max(-1.0, min(1.0, cosine_similarity(first, second)))
    return round(((similarity + 1) / 2) * 100)


def calculate_overall_score(skill_score: int, semantic_match: int) -> int:
    """Combine deterministic skill and semantic signals."""
    return round((skill_score * 0.6) + (semantic_match * 0.4))
