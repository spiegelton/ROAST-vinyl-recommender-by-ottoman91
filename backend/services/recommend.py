# backend/services/recommend.py

def recommend_record_logic(record_name: str) -> dict:
    """
    Placeholder for the real recommendation logic.
    This is where you'd query databases, compare embeddings, etc.
    For now, let's just do a simple example:
    If the record name starts with 'A', recommend it.
    """
    if record_name.lower().startswith("a"):
        return {
            "recommendation": "Buy",
            "reason": "We like records that start with 'A'."
        }
    else:
        return {
            "recommendation": "Don't Buy",
            "reason": "Not an 'A' record—just a silly example."
        }
