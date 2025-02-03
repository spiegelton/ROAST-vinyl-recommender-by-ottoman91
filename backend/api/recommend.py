# backend/api/recommend.py

from fastapi import APIRouter
from pydantic import BaseModel

# Import the core logic from services
from services.recommend import recommend_record_logic

# Create a router object to group related endpoints
router = APIRouter()

# Define a Pydantic model for the request body
class RecommendRequest(BaseModel):
    record_name: str

@router.post("/recommend")
def recommend_record(req: RecommendRequest):
    """
    This endpoint delegates business logic to the 'recommend_record_logic' function.
    """
    result = recommend_record_logic(req.record_name)
    return {
        "record_name": req.record_name,
        "recommendation": result["recommendation"],
        "reason": result["reason"]
    }
