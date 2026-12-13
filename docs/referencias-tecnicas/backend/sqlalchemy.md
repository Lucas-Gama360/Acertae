# SQLAlchemy — Referência Técnica (Acertaê)

## 1. O que é e função no Acertaê
ORM do backend (versão 2.0), usado para modelos e acesso a dados no PostgreSQL.

## 2. Instalação
Ainda não listada em `pyproject.toml` (dependência futura a adicionar). Versão alvo: SQLAlchemy 2.0.

## 3. Comandos mais utilizados
- `alembic revision --autogenerate -m "msg"` (gera migração a partir dos models).

## 4. Exemplos práticos
```python
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Trip(Base):
    __tablename__ = "trips"
    id: Mapped[int] = mapped_column(primary_key=True)
```

## 5. Conceitos importantes
- Declarative base, sessions, engine, migrations via Alembic.

## 6. Boas práticas
- Usar estilo 2.0 (`Mapped`/`mapped_column`).
- Não commitar sessões abertas.

## 7. Erros comuns
- `DetachedInstanceError`: acessar atributos fora da sessão.

## 8. Documentação oficial
- https://docs.sqlalchemy.org/