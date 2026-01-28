"""Free AI summary for educational purposes (no API key, no installation needed)."""

def summarize_text(text: str) -> str:
    """
    Basic heuristic summarizer: extracts key sentences or truncates.
    """
    if not text:
        return "No content to summarize."

    import re
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    if sentences and len(sentences) > 1:
        # Take first 2 sentences, but limit total length
        summary = ' '.join(sentences[:2])
        if len(summary) > 100:
            summary = summary[:100].rstrip() + "..."
        return summary
    else:
        # No sentences or single block: truncate to 50 chars
        return text[:50].rstrip() + "..." if len(text) > 50 else text
