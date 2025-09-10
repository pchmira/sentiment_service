from pydantic import BaseModel, Field

class ReviewCreateRequest(BaseModel):
    text: str = Field(..., description="Здесь будет текст, который будем фильтровать")
