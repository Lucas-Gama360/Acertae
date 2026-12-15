from sqlalchemy import create_engine, text

from app.core.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    echo=True
)

def test_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print(f"Resultado da conexão: {result.scalar()}")

# esse arquivo é responsável por criar a conexão com o banco de dados usando SQLAlchemy. Ele importa as configurações do arquivo config.py, cria um engine de conexão com o banco de dados usando a URL fornecida nas configurações e define uma função test_connection() que executa uma consulta simples para verificar se a conexão está funcionando corretamente.