# Poetry — Referência Técnica (Acertaê)

## 1. O que é e função no Acertaê
Gerenciador de dependências e ambiente virtual do backend.

## 2. Instalação e configuração
- Poetry gerencia as dependências e o ambiente virtual.
- O ambiente virtual está configurado dentro do projeto (`.venv`).
- Utilizamos Python 3.14, com a restrição de versão definida no `pyproject.toml` (`>=3.14,<3.15`).

## 3. Comandos mais utilizados
```bash
poetry add fastapi "uvicorn[standard]"
poetry run uvicorn app.main:app --reload
poetry install
poetry show fastapi
```

## 4. Exemplos práticos
```bash
poetry install          # instala dependências do lock
poetry add <pacote>     # adiciona dependência
poetry run <comando>    # executa no venv
```

## 5. Conceitos importantes
- `pyproject.toml` (manifesto), `poetry.lock` (lockfile).
- `package-mode = false` (projeto não publicável).

## 6. Boas práticas
- Commitar `poetry.lock`.
- Usar `poetry run` para comandos.

## 7. Erros comuns
- Venv em local errado: configurar `virtualenvs.in-project true`.

## 8. Documentação oficial
- https://python-poetry.org/docs/