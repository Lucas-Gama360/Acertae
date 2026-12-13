# PostgreSQL — Referência Técnica (Acertaê)

## 1. O que é e função no Acertaê
Banco de dados relacional principal (dados de viagens, lançamentos, usuários).

## 2. Instalação e configuração
- Imagem dev: `postgres:15-alpine`.
- DB: `acerta`, user: `acerta`.

## 3. Comandos mais utilizados
```bash
psql -U acerta -d acerta
pg_isready
```

## 4. Exemplos práticos
```sql
SELECT * FROM trips LIMIT 10;
```

## 5. Conceitos importantes
- ACID, índices, RLS (futuro para multi-tenancy).

## 6. Boas práticas
- Backups regulares; migrações versionadas (Alembic).

## 7. Erros comuns
- Conexão recusada: verificar host/porta e serviço healthy.

## 8. Documentação oficial
- https://www.postgresql.org/docs/