# Python — Referência Técnica (Acertaê)

## 1. O que é e função no Acertaê
Linguagem principal do backend. Executa a API FastAPI, modelos SQLAlchemy e migrações Alembic.

## 2. Instalação e configuração
- Versão: Python 3.14 (restrição `>=3.14,<3.15` em `backend/pyproject.toml`).
- Ambiente virtual dentro do projeto: `backend/.venv`.
- Criado via Poetry: `poetry install`.

## 3. Comandos mais utilizados
```bash
python --version
python -m venv .venv
.venv/bin/python -c "import fastapi; print(fastapi.__version__)"
```

## 4. Exemplos práticos
```python
# backend/app/main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}
```

## 5. Conceitos importantes
- Tipagem, async/await, módulos, pacotes.
- Virtualenv isolado por projeto.

## 6. Boas práticas
- Fixar versão no `pyproject.toml`.
- Usar `.venv` local.
- Lint/format (ruff/black) — a definir.

## 7. Erros comuns
- Versão incompatível: verificar `requires-python`.
- Módulo não encontrado: rodar com `poetry run`.

## 8. Documentação oficial
- https://docs.python.org/3/