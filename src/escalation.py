import json

SENSITIVE_KEYWORDS = [
    "refund",
    "billing",
    "duplicate charge",
    "legal",
    "lawsuit",
    "account deletion"
]


def should_escalate(query, retrieved_count):

    query_lower = query.lower()

    if retrieved_count == 0:
        return True

    for keyword in SENSITIVE_KEYWORDS:
        if keyword in query_lower:
            return True

    return False


def create_handoff(
    persona,
    query,
    docs_used,
    conversation_history=None
):

    return {
        "persona": persona,
        "issue": query,
        "conversation_history": conversation_history or [],
        "documents_used": docs_used,
        "attempted_steps": [
            "Knowledge base search",
            "Persona detection",
            "RAG retrieval"
        ],
        "recommendation": "Human review required"
    }