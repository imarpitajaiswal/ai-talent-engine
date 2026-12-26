from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # The Groq API Key will be read automatically from your .env file
    GROQ_API_KEY: str
    GROQ_CHAT_MODEL: str = "openai/gpt-oss-120b"
    GROQ_EVAL_MODEL: str = "openai/gpt-oss-20b"

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()