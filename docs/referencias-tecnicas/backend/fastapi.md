# FastAPI — Referência Técnica (Acertaê)

## 1. O que é e função no Acertaê
Framework web para a API REST do backend. Gera OpenAPI automaticamente; documentação interativa em `/docs`.

## 2. Instalação e configuração
```bash
poetry add fastapi "uvicorn[standard]"
```
- Versão efetivamente instalada: **0.165.1** (FastAPI), **0.55.0** (Uvicorn) — verificado no `.venv`.
- Servidor de desenvolvimento executado com Uvicorn.

## 3. Comandos mais utilizados
```bash
poetry run uvicorn app.main:app --reload
poetry show fastapi
```
- Documentação interativa disponível em `/docs` (Swagger UI) e `/redoc`.

## 4. Exemplos práticos
```python
from fastapi import FastAPI

app = FastAPI(title="Acertaê API")

@app.get("/health")
def health():
    return {"status": "ok"}
```

## 5. Conceitos importantes
- Routers, dependências (`Depends`), Pydantic schemas, OpenAPI.
- Async endpoints.

## 6. Boas práticas
- Versionar API em `/api/v1`.
- Validação no backend como source of truth.

## 7. Erros comuns
- CORS em dev: configurar `CORSMiddleware`.
- Porta em uso: trocar `--port`.

## 8. Documentação oficial
- https://fastapi.tiangolo.com/