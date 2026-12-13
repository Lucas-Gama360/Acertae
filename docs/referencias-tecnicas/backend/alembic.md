# Alembic — Referência Técnica (Acertaê)

## 1. O que é e função no Acertaê
Ferramenta de migrações de banco de dados para o backend (PostgreSQL).

## 2. Instalação
Dependência futura (a adicionar ao `pyproject.toml`).

## 3. Comandos mais utilizados
```bash
alembic init alembic
alembic revision --autogenerate -m "mensagem"
alembic upgrade head
alembic downgrade -1
```

## 4. Exemplos práticos
- Configurar `sqlalchemy.url` em `alembic.ini` ou via env.

## 5. Conceitos importantes
- Revisions, head, autogenerate, downgrade.

## 6. Boas práticas
- Revisar migrações autogeradas antes de aplicar.
- Versionar migrações no git.

## 7. Erros comuns
- Múltiplas heads: usar `alembic merge`.

## 8. Documentação oficial
- https://alembic.sqlalchemy.org/