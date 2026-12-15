from fastapi import FastAPI, Depends # O depends faz o framework executar uma função (ou outro objeto chamável) antes da rota e passar o retorno dela como parâmetro
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.database.session import get_db

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION
)

@app.get("/")
def home():
    return {"message": "Bem-vindo à API do Acertaê!"}

@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    """
    Rota de teste para validar a conexão ativa com o PostgreSQL.
    """
    # text() é usado para executar consultas SQL brutas de forma segura no SQLAlchemy 2.x
    result = db.execute(text("SELECT 1")).scalar()
    
    return {
        "message": "Conexão com o banco de dados bem-sucedida!",
        "database_result": result
    }