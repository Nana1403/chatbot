from pydantic_settings import BaseSettings
from pydantic import BaseModel, Field

class Settings(BaseSettings): 
     OPENAI_API_KEY: str
     SECRET_SESSION_KEY: str
     MODEL_NAME: str = "gpt-4.1-mini"
     
     class Config:
        env_file = ".env"


class ChatRequest(BaseModel):
    user_question: str = Field(..., min_length=2)


class ChatResponse(BaseModel):
    answer: str

settings = Settings()