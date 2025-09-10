from fastapi import APIRouter
from app.schemas.request_review_create import ReviewCreateRequest
from app.schemas.response_sentiment_schema import SentimentResponse

router = APIRouter(prefix="/reviews", tags=["reviews"])

@router.post("/predict", response_model=SentimentResponse)
async def predict_sentiment(review: ReviewCreateRequest):
    sentiment, confidence = 0, 0
    return {"sentiment": sentiment, "confidence": confidence}
