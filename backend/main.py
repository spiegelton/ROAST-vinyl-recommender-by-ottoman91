# backend/main.py

from fastapi import FastAPI
from api.recommend import router as recommend_router  # import your router

# Create a FastAPI "app" instance
app = FastAPI()

@app.get("/ping")
def ping():
    """
    A simple health-check endpoint.
    When you GET this endpoint, it returns a JSON response with a "message" key.
    """
    return {"message": "Pong!"}

# Include the recommendation router with a prefix /api
app.include_router(recommend_router, prefix="/api")
