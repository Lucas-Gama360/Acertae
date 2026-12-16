# 04 — Arquitetura Geral

> **Status:** Proposta arquitetural para discussão e aprovação.  
> Define a comunicação Frontend ↔ Backend, padrões de projeto e decisões técnicas transversais.

---

## 1. Visão Macro

```text
┌─────────────────────────────────────────────────────────────────┐
│                        USUÁRIO (Motorista)                      │
│                    Celular Android / iOS                        │
└──────────────────────────┬──────────────────────────────────────┘
                           │ HTTPS / WSS
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FRONTEND (PWA)                             │
│  React + TypeScript + Vite + Tailwind CSS + Workbox            │
│  - Interface mobile-first                                       │
│  - IndexedDB (offline-first)                                    │
│  - Service Worker (cache, background sync)                     │
│  - Web Share API, Camera API, File API                         │
└──────────────────────────┬──────────────────────────────────────┘
                           │ REST API (JSON) + WebSocket (opcional)
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                       BACKEND (API)                             │
│  FastAPI + SQLAlchemy 2.0 + PostgreSQL + Alembic               │
│  - Autenticação JWT (Access + Refresh)                         │
│  - Validação de regras de negócio (source of truth)            │
│  - Geração de relatórios (openpyxl, ReportLab)                 │
│  - Upload de arquivos (S3/MinIO/local)                         │
│  - WebSocket para sync status / notificações (futuro)          │
└──────────────────────────┬──────────────────────────────────────┘
                           │
           ┌───────────────┼───────────────┐
           ▼               ▼               ▼
    ┌────────────┐  ┌────────────┐  ┌────────────┐
    │ PostgreSQL │  │  Storage   │  │  Redis     │
    │  (Dados)   │  │ (Anexos)   │  │ (Cache/    │
    │            │  │            │  │  Sessions) │
    └────────────┘  └────────────┘  └────────────┘
```

---

## 2. Frontend — Arquitetura Detalhada

### 2.1 Stack e Ferramentas

| Item | Escolha | Justificativa |
|------|---------|---------------|
| Framework | React 18+ | Ecossistema maduro, hooks, concorrência |
| Linguagem | TypeScript (strict) | Segurança de tipos, refatoração segura |
| Build | Vite 5+ | Dev server rápido, build otimizado, PWA plugin nativo |
| Estilos | Tailwind CSS 3+ | Utility-first, responsivo nativo, bundle pequeno, dark mode |
| Estado Global | Zustand + React Query (TanStack Query) | Simples, performático, cache de servidor nativo |
| Roteamento | React Router v6+ | Padrão, lazy loading, type-safe routes |
| Formulários | React Hook Form + Zod | Validação schema-first, performance |
| HTTP Client | Axios (com interceptors) ou Fetch nativo + wrapper | Interceptors para auth, retry, logging |
| PWA | vite-plugin-pwa (Workbox) | Cache strategies, background sync, install prompt |
| Offline DB | IndexedDB via idb ou Dexie.js | Promises, types, query builder |
| Testes | Vitest + Testing Library + Playwright | Unit, integração, E2E |
| Lint/Format | ESLint (typescript-eslint) + Prettier + Husky | Qualidade automatizada |

### 2.2 Estrutura de Pastas (Proposta)

```text
frontend/
├── public/                 # Assets estáticos (manifest, icons, robots)
├── src/
│   ├── app/                # Providers, roteamento, layout raiz
│   │   ├── providers.tsx   # QueryClient, AuthProvider, ThemeProvider
│   │   ├── router.tsx      # Rotas + lazy loading + guards
│   │   └── layout.tsx      # Shell: header, bottom nav, outlet
│   ├── features/           # Módulos por domínio (domain-driven)
│   │   ├── trips/
│   │   │   ├── api/        # Endpoints, tipos de request/response
│   │   │   ├── components/ # Componentes específicos de viagem
│   │   │   ├── hooks/      # Hooks de negócio (useTrip, useTripActions)
│   │   │   ├── pages/      # Páginas: TripList, TripDetail, TripForm
│   │   │   ├── types.ts    # Tipos TypeScript da feature
│   │   │   └── index.ts    # Barrel export
│   │   ├── fueling/
│   │   ├── expense/
│   │   ├── advance/
│   │   ├── attachment/
│   │   ├── report/
│   │   ├── auth/
│   │   ├── settings/
│   │   └── vehicle/
│   ├── shared/             # Código compartilhado entre features
│   │   ├── components/     # UI primitives (Button, Input, Card, Modal, BottomSheet)
│   │   ├── hooks/          # Hooks genéricos (useLocalStorage, useOnline, useDebounce)
│   │   ├── utils/          # Helpers (formatCurrency, formatDate, cn, validation)
│   │   ├── types/          # Tipos globais (ApiResponse, Paginated, User)
│   │   ├── constants/      # Enums, configurações, regex
│   │   └── styles/         # Tailwind config extensions, global.css
│   ├── services/           # Camada de infraestrutura
│   │   ├── api/            # Cliente HTTP (axios instance, interceptors)
│   │   ├── auth/           # Token storage, refresh logic
│   │   ├── storage/        # IndexedDB wrapper (Dexie), sync queue
│   │   ├── sync/           # Background sync logic, conflict resolution
│   │   └── notifications/  # Push/local notifications (futuro)
│   ├── styles/
│   │   └── globals.css     # @tailwind base/components/utilities + custom
│   ├── main.tsx            # Entry point
│   └── vite-env.d.ts       # Tipos Vite
├── index.html
├── package.json
├── tsconfig.json
├── vite.config.ts          # + vite-plugin-pwa config
├── tailwind.config.js
├── postcss.config.js
├── .eslintrc.cjs
├── .prettierrc
└── README.md
```

### 2.3 Padrões de Projeto Frontend

#### Feature-First (Domain-Driven)
- Cada feature em `src/features/<feature>/` é **autocontida**: tipos, API, componentes, hooks, páginas.
- `shared/` só contém código **realmente genérico** (UI kit, hooks utilitários, tipos base).
- **Barrel exports** (`index.ts`) em cada feature para imports limpos.

#### Separação de Responsabilidades
| Camada | Responsabilidade | Onde |
|--------|------------------|------|
| **API Types/Contracts** | Tipos de request/response, Zod schemas | `features/*/api/` |
| **Server State** | Fetch, cache, invalidação, optimistic updates | `features/*/hooks/` (via React Query) |
| **Client State** | UI state, formulários, offline queue | `features/*/hooks/` (Zustand/local) |
| **Business Logic** | Regras de validação, cálculos derivados (readonly) | `features/*/hooks/` + `utils/` |
| **UI Components** | Apresentação pura, sem lógica de negócio | `features/*/components/` + `shared/components/` |
| **Pages** | Orquestração: carrega dados, passa para componentes | `features/*/pages/` |

#### Offline-First (PWA)
```
┌────────────────────────────────────────────────────────────┐
│                    REACT COMPONENT                         │
│  (useMutation / useQuery via React Query)                  │
└──────────────────────────┬─────────────────────────────────┘
                           │
         ┌─────────────────┼─────────────────┐
         ▼                 ▼                 ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│  ONLINE       │ │  OFFLINE      │ │  SYNC QUEUE   │
│  → API direto │ │ → IndexedDB   │ │ → Background  │
│  → Invalida   │ │ → Otimista    │ │   Sync (SW)   │
│    cache      │ │ → Enfileira   │ │ → Retry/      │
└───────────────┘ └───────────────┘    Conflict     │
                              │        Resolution   │
                              └─────────────────────┘
```
- **React Query** gerencia cache online + mutations.
- **IndexedDB (Dexie)** persiste dados offline + fila de sincronização.
- **Service Worker (Workbox)**: cache estático (app shell) + cache dinâmico (API GET) + Background Sync API para mutations.
- **Conflitos**: Estratégia "last write wins" com timestamp + notificação ao usuário se houver divergência.

#### Autenticação e Autorização
- **JWT**: Access Token (curto, 15-30min) + Refresh Token (longo, 30d, rotação).
- **Armazenamento**: Access em memória (Zustand/React Query), Refresh em `httpOnly` Secure Cookie **ou** `SecureStore` (expo/web) — *decisão backend*.
- **Interceptadores Axios**: Auto-refresh em 401, retry da request original.
- **Guards de rota**: `requireAuth`, `requireRole` (futuro).

---

## 3. Backend — Arquitetura (Visão para Integração)

> **Responsabilidade do desenvolvedor backend.** Documentado aqui para alinhamento de contratos.

### 3.1 Estrutura Sugerida (FastAPI)

```text
backend/
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   ├── routes/
│   │   │   │   ├── trips.py
│   │   │   │   ├── fueling.py
│   │   │   │   ├── expense.py
│   │   │   │   ├── advance.py
│   │   │   │   ├── attachment.py
│   │   │   │   ├── report.py
│   │   │   │   ├── auth.py
│   │   │   │   ├── user.py
│   │   │   │   └── vehicle.py
│   │   │   └── router.py       # Agrega todos os routers
│   │   └── deps.py             # Dependências: get_db, get_current_user, etc.
│   ├── core/
│   │   ├── config.py           # Settings (pydantic-settings)
│   │   ├── security.py         # Hash, JWT, tokens
│   │   ├── database.py         # Engine, session, base
│   │   └── exceptions.py       # Exception handlers globais
│   ├── models/                 # SQLAlchemy models
│   ├── schemas/                # Pydantic schemas (request/response)
│   ├── services/               # Business logic (regras de negócio)
│   │   ├── trip_service.py
│   │   ├── financial_service.py # Cálculos: comissão, saldo, etc.
│   │   ├── report_service.py   # openpyxl, ReportLab
│   │   └── storage_service.py  # Upload/download anexos
│   ├── repositories/           # Data access (opcional, ou direto no service)
│   └── main.py                 # FastAPI app, middleware, lifespan
├── alembic/                    # Migrations
├── tests/
├── requirements.txt / pyproject.toml
├── Dockerfile
└── README.md
```

### 3.2 Princípios de API

- **RESTful** com JSON.
- **Versionamento** em URL: `/api/v1/...`.
- **Padrão de resposta**:
  ```json
  // Sucesso único
  { "data": { ... }, "meta": { } }
  // Lista paginada
  { "data": [ ... ], "meta": { "page": 1, "page_size": 20, "total": 100 } }
  // Erro
  { "error": { "code": "VALIDATION_ERROR", "message": "...", "details": [ ... ] } }
  ```
- **Códigos HTTP**: 200, 201, 204, 400, 401, 403, 404, 409, 422, 500.
- **Idempotência**: `Idempotency-Key` header para POST/PUT (importante para retry offline).
- **Filtros/Paginação**: Query params padronizados (`?page=1&page_size=20&sort=-created_at&status=in_progress`).
- **Upload de arquivos**: Presigned URL (S3/MinIO) ou multipart direto — *definir com backend*.

---

## 4. Comunicação Frontend ↔ Backend

### 4.1 Contrato de Integração (OpenAPI)
- Backend gera `openapi.json` (FastAPI nativo).
- Frontend consome via **Orval** ou **openapi-typescript-codegen** para gerar:
  - Tipos TypeScript de request/response.
  - Cliente tipado (Axios/Fetch) com hooks React Query.
- **Workflow**: Backend commita `openapi.json` → Frontend roda script de geração → PR com tipos atualizados.

### 4.2 Autenticação
```
Login (POST /api/v1/auth/login)
  → Response: { access_token, refresh_token, user }
  → Frontend armazena access em memória, refresh em cookie/httpOnly

Request autenticada
  → Header: Authorization: Bearer <access_token>

401 (Access expirado)
  → Frontend intercepta → POST /api/v1/auth/refresh (com refresh token)
  → Novo access_token → Retry request original
```

### 4.3 Sincronização Offline
| Cenário | Frontend | Backend |
|---------|----------|---------|
| Criar registro offline | Salva no IndexedDB + `sync_queue` (status: pending) | — |
| App volta online | Service Worker Background Sync dispara | — |
| Processar fila | Para cada item: POST/PUT com `Idempotency-Key` | Processa, retorna 201/200 |
| Sucesso | Marca item como `synced`, remove da fila | — |
| Conflito (409) | Notifica usuário, mostra diff, permite resolver | Retorna versão servidor |
| Erro de rede | Reagenda com backoff exponencial | — |

---

## 5. Infraestrutura (Docker Compose)

### 5.1 Serviços (Desenvolvimento)

```yaml
# infra/docker-compose.yml (resumo)
services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: acerta
      POSTGRES_USER: acerta
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    ports: ["5432:5432"]
    healthcheck: pg_isready

  redis:
    image: redis:7-alpine
    ports: ["6379:6379"]
    # Cache, sessions, rate limiting

  backend:
    build: ../backend
    ports: ["8000:8000"]
    environment:
      DATABASE_URL: postgresql://acerta:${DB_PASSWORD}@postgres:5432/acerta
      REDIS_URL: redis://redis:6379/0
      JWT_SECRET: ${JWT_SECRET}
      STORAGE_TYPE: local  # ou s3/minio
    volumes:
      - ../backend:/app  # Hot reload dev
    depends_on:
      postgres: { condition: service_healthy }
      redis: { condition: service_started }

  frontend:
    build: ../frontend
    ports: ["5173:5173"]
    environment:
      VITE_API_BASE_URL: http://localhost:8000/api/v1
    volumes:
      - ../frontend:/app
      - /app/node_modules
    depends_on: [backend]

  # Produção: adicionar nginx (reverse proxy, SSL, static files), 
  # certbot, object storage (MinIO/S3), monitoring

volumes:
  pgdata:
```

### 5.2 Variáveis de Ambiente (`.env.example`)

```bash
# Backend
DATABASE_URL=postgresql://user:pass@localhost:5432/acerta
REDIS_URL=redis://localhost:6379/0
JWT_SECRET=super-secret-change-in-prod
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=30
STORAGE_TYPE=local  # local | s3 | minio
S3_ENDPOINT=
S3_BUCKET=
S3_ACCESS_KEY=
S3_SECRET_KEY=
CORS_ORIGINS=http://localhost:5173,https://app.acerta.com.br

# Frontend (VITE_* expostos ao cliente)
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=Acertaê
```

---

## 6. Segurança (Transversal)

| Camada | Medidas |
|--------|---------|
| **Transporte** | HTTPS obrigatório (TLS 1.2+), HSTS, CSP |
| **Autenticação** | JWT RS256/HS256, rotation de refresh token, revogação (blocklist em Redis) |
| **Autorização** | RBAC simples (user/admin futuro), ownership check em todos endpoints |
| **Dados Sensíveis** | CPF/CNH criptografados em repouso (pgcrypto ou app-level), logs sem PII |
| **Upload** | Validação MIME + extensão, size limit (10MB), sanitização nome, scan antivírus (futuro) |
| **Rate Limiting** | Por IP/usuário (Redis), stricter em auth endpoints |
| **Headers** | `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin` |
| **LGPD** | Consentimento, direito à exclusão (anonymize + soft delete), portabilidade (export JSON) |

---

## 7. Observabilidade

| Item | Frontend | Backend |
|------|----------|---------|
| **Logs** | Console estruturado (dev), Sentry (prod) | Structlog/JSON, Loki/ELK |
| **Erros** | Error Boundary + Sentry | FastAPI exception handlers + Sentry |
| **Métricas** | Web Vitals (CLS, LCP, FID) | Prometheus (request latency, DB pool, errors) |
| **Tracing** | — | OpenTelemetry (spans DB, HTTP, external) |
| **Health Checks** | `/health` (PWA) | `/health` (liveness/readiness) |

---

## 8. Decisões Arquiteturais Registradas (ADR Log)

| ADR | Título | Status | Data |
|-----|--------|--------|------|
| 001 | Stack: React + TypeScript + Vite + Tailwind + PWA | **Aprovado** | 2026-12-02 |
| 002 | Stack Backend: FastAPI + PostgreSQL + SQLAlchemy + Alembic | **Aprovado** | 2026-12-02 |
| 003 | Offline-first com IndexedDB + Service Worker Background Sync | **Proposto** | 2026-12-02 |
| 004 | Feature-first folder structure no frontend | **Proposto** | 2026-12-02 |
| 005 | Estado global: Zustand + React Query (TanStack Query) | **Proposto** | 2026-12-02 |
| 006 | Autenticação: JWT Access + Refresh (httpOnly cookie) | **A Validar** | 2026-12-02 |
| 007 | Upload de anexos: Presigned URL (S3/MinIO) | **A Validar** | 2026-12-02 |
| 008 | Geração de tipos frontend a partir de OpenAPI (Orval) | **Proposto** | 2026-12-02 |

---

## 8. Considerações para Fase 2 — Plataforma Empresarial

> **Não implementar no MVP.** Documentado para avaliação de viabilidade arquitetural e reversibilidade.

### 8.1 Multi-Tenancy / Isolamento de Dados
| Abordagem | Prós | Contras | Recomendação Inicial |
|-----------|------|---------|---------------------|
| **Shared DB, Shared Schema** (coluna `company_id` + RLS) | Simples, custo baixo, migração fácil | Vazamento de dados se RLS falhar | **Recomendado para início** |
| **Shared DB, Separate Schemas** | Isolamento lógico forte | Complexidade de migração, connection pooling | Avaliar se necessário |
| **Separate Databases** | Isolamento total | Custo alto, operacional complexo | Não recomendado agora |

**Decisão sugerida:** Começar com **Shared DB + `company_id` em todas as tabelas + Row Level Security (RLS) no PostgreSQL**. Permite evoluir para schemas separados se necessário.

### 8.2 Modelo de Usuário e Permissões (RBAC)
| Papel | Escopo | Permissões Principais |
|-------|--------|----------------------|
| `driver` | Própria conta / Viagens da empresa vinculada | CRUD próprias viagens, lançamentos, relatórios próprios |
| `company_admin` | Empresa específica | Gerenciar motoristas, ver todas viagens da empresa, relatórios gerenciais, configurações empresa |
| `super_admin` | Plataforma toda | Gerenciar empresas, usuários globais, métricas plataforma, billing |

**Transição motorista independente → vinculado:**
- Motorista se cadastra sozinho (`company_id = NULL`).
- Empresa convida via email/token → Motorista aceita → `CompanyMember` criado com `role=driver`, `status=active`.
- Viagens futuras: `Trip.company_id` preenchido automaticamente.
- Viagens passadas: mantêm `company_id = NULL` (histórico pessoal).

### 8.3 Evolução dos Relatórios
| MVP (Individual) | Fase 2 (Empresa) |
|------------------|-------------------|
| Relatório por viagem | Relatório consolidado por período/empresa |
| Frota do motorista | Frota da empresa + veículos por motorista |
| Saldo individual | Indicadores: ticket médio, custo/km, margem por viagem |
| Excel/PDF download | Dashboard web + export agendado + API |

### 8.4 Integrações Externas (Arquitetura de Plugins)
```
┌─────────────────────────────────────────────────────────────┐
│                    BACKEND CORE                             │
│  (Trips, Financial, Reports, Auth, Users)                  │
└──────────────────────────┬──────────────────────────────────┘
                           │ Event Bus / Message Queue (Redis/RabbitMQ)
           ┌───────────────┼───────────────┐
           ▼               ▼               ▼
    ┌────────────┐  ┌────────────┐  ┌────────────┐
    │  Routing   │  │   Toll     │  │   Fuel     │
    │  Service   │  │  Service   │  │  Service   │
    │ (Google/   │  │ (Sem Parar,│  │ (Petrobras,│
    │  OSRM,     │  │  ConectCar)│  │  Ipiranga) │
    │  Mapbox)   │  │            │  │            │
    └────────────┘  └────────────┘  └────────────┘
           │               │               │
           └───────────────┼───────────────┘
                           ▼
                  ┌────────────────┐
                  │  OCR Service   │
                  │ (AWS Textract, │
                  │  Google Vision)│
                  └────────────────┘
```

- **Padrão:** Serviços isolados, comunicam via eventos assíncronos.
- **Frontend:** Não acopla a integrações; consome dados enriquecidos via API core.
- **Configuração:** Feature flags por empresa/integração.

### 8.5 OCR / Digitalização Inteligente
- **Fluxo:** Upload anexo → Evento `attachment.uploaded` → Worker OCR → Extrai: valor, data, CNPJ, categoria sugerida → Atualiza `Expense`/`Fueling`/`Advance` com `ocr_data` (JSON) → Notifica frontend.
- **MVP:** Sem OCR. Usuário preenche manual.
- **Fase 2:** OCR opcional, com revisão humana antes de confirmar.

### 8.6 Reversibilidade (Se Fase 2 For Abandonada)
| Documento | Ação de Reversão |
|-----------|------------------|
|| `00-visao-geral.md` | Remover seção "Fase 2" e "Orientações Arquiteturais para Evolução" |
|| `01-regras-de-negocio.md` | Remover seção "Itens para Fase 2" |
|| `02-requisitos.md` | Remover requisitos 🔵 (Fase 2) |
|| `03-modelagem-banco.md` | Remover seção "Preparação para Fase 2" |
| `04-arquitetura.md` | Remover seção 8 inteira |
| `05-api.md` | Remover endpoints/contratos de empresa |
| `07-roadmap.md` | Remover Fase 5+ referente a empresa |
| `08-duvidas-negocio.md` | Remover seção "Integrações Futuras" |

> **Princípio:** A documentação do MVP deve permanecer **autossuficiente e limpa**. Tudo referente à Fase 2 está isolado em seções claramente marcadas.

---

## 8. Decisões Arquiteturais Registradas (ADR Log)

|| ADR | Título | Status | Data ||
|-----|--------|--------|------|
| 001 | Stack: React + TypeScript + Vite + Tailwind + PWA | **Aprovado** | 2026-12-02 |
| 002 | Stack Backend: FastAPI + PostgreSQL + SQLAlchemy + Alembic | **Aprovado** | 2026-12-02 |
| 003 | Offline-first com IndexedDB + Service Worker Background Sync | **Proposto** | 2026-12-02 |
| 004 | Feature-first folder structure no frontend | **Proposto** | 2026-12-02 |
| 005 | Estado global: Zustand + React Query (TanStack Query) | **Proposto** | 2026-12-02 |
| 006 | Autenticação: JWT Access + Refresh (httpOnly cookie) | **A Validar** | 2026-12-02 |
| 007 | Upload de anexos: Presigned URL (S3/MinIO) | **A Validar** | 2026-12-02 |
| 008 | Geração de tipos frontend a partir de OpenAPI (Orval) | **Proposto** | 2026-12-02 |
| **009** | **Arredondamento monetário: regra comercial (>=5 arredonda)** | **Aprovado** | **2026-12-02** |
| **010** | **Tema: claro/escuro via Tailwind dark mode (class strategy)** | **Aprovado** | **2026-12-02** |
| **011** | **Mobile: PWA única base (Android/iOS); iOS nativo futuro se necessário** | **Aprovado** | **2026-12-02** |

---

## 10. Referências Cruzadas

- `00-visao-geral.md` — Contexto do produto e três fases evolutivas.
- `02-requisitos.md` — Requisitos que fundamentam decisões.
- `03-modelagem-banco.md` — Entidades que a API expõe.
- `05-api.md` — Contratos detalhados de endpoints.
- `07-roadmap.md` — Fases de implementação desta arquitetura.