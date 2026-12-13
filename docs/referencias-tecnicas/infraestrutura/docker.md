# Docker — Referência Técnica (Acertaê)

## 1. O que é e função no Acertaê
Containerização dos serviços (PostgreSQL, Redis, backend, frontend) via Docker Compose (desenvolvimento).

## 2. Instalação e configuração
- Docker + Docker Compose.

## 3. Comandos mais utilizados
```bash
docker compose up -d
docker compose down
docker compose logs -f backend
```

## 4. Exemplos práticos
- Ver `docs/04-arquitetura.md` seção 5 (docker-compose resumo).

## 5. Conceitos importantes
- Imagens, volumes, redes, healthchecks.

## 6. Boas práticas
- Não commitar segredos; usar `.env`.

## 7. Erros comuns
- Porta em uso; volumes persistentes.

## 8. Documentação oficial
- https://docs.docker.com/