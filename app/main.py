from fastapi import FastAPI
from app.api.endpoints import router
from app.core.config import settings

app = FastAPI(title=settings.APP_NAME)

app.include_router(router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "PDF to Markdown Converter API"}
