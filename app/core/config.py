from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "PDF to Markdown Converter"
    OPENAI_API_KEY: str = ""

    class Config:
        env_file = ".env"


settings = Settings()
