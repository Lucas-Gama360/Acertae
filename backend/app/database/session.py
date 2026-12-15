
from sqlalchemy.orm import sessionmaker, Session
from collections.abc import Generator
from app.database.connection import engine

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False
)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

# Esse arquivo cria a session que é utilizada pelo banco de dados. Ele importa o engine do arquivo connection.py e cria uma SessionLocal usando sessionmaker do SQLAlchemy. A função get_db() é um gerador que fornece uma sessão de banco de dados para ser usada em operações de CRUD, garantindo que a sessão seja fechada corretamente após o uso.