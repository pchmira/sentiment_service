from pydantic import BaseModel, Field

class SentimentResponse(BaseModel):
    sentiment: str = Field(..., description=("Оценка текста по тональности"))
    confidence: float = Field(..., description=("Оценка уверенности ответа ИИ"))