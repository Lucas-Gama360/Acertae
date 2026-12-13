
from fastapi import FastAPI

from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION
)


@app.get("/")
def home():
    return {"message": "Bem-vindo à API do Acertaê!"}
