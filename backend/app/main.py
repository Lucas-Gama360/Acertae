from fastapi import FastAPI

app = FastAPI(
    title="Acertaê API",
    description="API para gerenciamento de viagens e acertos.",
    version="0.1.0"
)


@app.get("/")
def home():
    return {"message": "Bem-vindo à API do Acertaê!"}