# 05 — API: Visão Inicial de Recursos e Contratos

> **Status:** Proposta inicial para discussão e alinhamento com o backend.  
> **Não implementar** sem aprovação. Contratos finais virão do OpenAPI gerado pelo FastAPI.

---

## 1. Convenções Globais

| Item | Padrão |
|------|--------|
| Base URL | `/api/v1` |
| Formato | JSON (`application/json`) |
| Auth | `Authorization: Bearer <access_token>` |
| Idempotência | Header `Idempotency-Key: <uuid>` em POST/PUT/PATCH |
| Paginação | `?page=1&page_size=20` (default 20, max 100) |
| Ordenação | `?sort=-created_at,updated_at` (prefixo `-` = desc) |
| Filtros | `?field=value&field__in=a,b&field__gte=100` |
| Datas | ISO 8601 UTC (`2026-12-02T13:30:00Z`) — **MVP usa DATE apenas para início/fim viagem** |
| Moeda | `decimal` string ou number com 2 casas (`"1234.56"`) |
| Erros | `{ "error": { "code": "STRING_CODE", "message": "Human readable", "details": [...] } }` |

### Códigos de Erro Comuns

| Code | HTTP | Descrição |
|------|------|-----------|
| `UNAUTHENTICATED` | 401 | Token inválido/ausente/expirado |
| `FORBIDDEN` | 403 | Sem permissão no recurso |
| `NOT_FOUND` | 404 | Recurso não existe |
| `VALIDATION_ERROR` | 422 | Falha de validação (Pydantic) |
| `CONFLICT` | 409 | Conflito de versão (offline sync) |
| `RATE_LIMITED` | 429 | Muitas requisições |
| `INTERNAL_ERROR` | 500 | Erro inesperado |

---

## 2. Recursos (Endpoints)

### 2.1 Autenticação (`/auth`)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/auth/login` | Login (email + password) → tokens + user |
| POST | `/auth/refresh` | Renovar access token (refresh token no body ou cookie) |
| POST | `/auth/logout` | Revogar refresh token (blocklist) |
| GET | `/auth/me` | Perfil do usuário logado |
| PATCH | `/auth/me` | Atualizar perfil (nome, telefone, senha, percentuais padrão, frota) |
| POST | `/auth/register` | **Futuro** — registro inicial (MVP: admin cria) |

#### `POST /auth/login`
```json
// Request
{ "email": "motorista@exemplo.com", "password": "senha123" }

// Response 200
{
  "data": {
    "access_token": "eyJ...",
    "refresh_token": "eyJ...",  // ou set-cookie httpOnly
    "token_type": "bearer",
    "expires_in": 1800,
    "user": { "id": "uuid", "email": "...", "full_name": "...", "cpf": "...", "default_commission_pct": 12.00, "default_advance_pct": 45.00, "fleet_info": "..." }
  }
}
```

---

### 2.2 Usuário (`/user`)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/user/profile` | Dados completos do motorista |
| PATCH | `/user/profile` | Atualizar dados (nome, telefone, % comissão padrão, % adiantamento padrão, frota) |

> **Removido do MVP:** Endpoints de veículos (`/vehicles/tractors`, `/vehicles/trailers`). Não influenciam no acerto.

---

### 2.3 Viagens (`/trips`)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/trips` | Listar viagens (paginado, filtros) |
| POST | `/trips` | Criar viagem |
| GET | `/trips/{id}` | Detalhe da viagem + resumo financeiro |
| PATCH | `/trips/{id}` | Atualizar viagem (apenas se `status=planned`) |
| POST | `/trips/{id}/start` | Iniciar viagem (status → `in_progress`, `actual_start_at` — **DATE no MVP**) |
| POST | `/trips/{id}/finish` | Finalizar viagem (status → `finished`, `actual_end_at` — **DATE no MVP**) |
| POST | `/trips/{id}/cancel` | Cancelar viagem |
| GET | `/trips/{id}/financial-summary` | Resumo financeiro detalhado (para dashboard) |
| DELETE | `/trips/{id}` | Soft delete (apenas se `planned` ou `cancelled`) |

#### Filtros `/trips`
```
?status=in_progress&page=1&page_size=20&sort=-created_at
?planned_start_at__gte=2026-01-01&planned_start_at__lte=2026-12-31
```

#### `POST /trips` Request
```json
{
  "origin": "São Paulo - SP",
  "destinations": ["Curitiba - PR", "Ponta Grossa - PR", "Londrina - PR"],  // Array: 1º = principal, demais = paradas
  "planned_start_at": "2026-12-10",           // DATE apenas no MVP
  "freight_total": "2500.00",
  "commission_pct": 12.00,
  "advance_pct": 45.00,
  "notes": "Entrega de 3 veículos"
}
```
> **Nota:** `destinations` substitui `destination` (agora é array). `tractor_id` e `trailer_id` removidos do MVP. `planned_start_at` é DATE (não datetime). Hora e km serão adicionados futuramente.

#### `GET /trips/{id}` Response
```json
{
  "data": {
    "id": "uuid",
    "origin": "São Paulo - SP",
    "destinations": ["Curitiba - PR", "Ponta Grossa - PR", "Londrina - PR"],
    "status": "in_progress",
    "freight_total": "2500.00",
    "commission_pct": 12.00,
    "advance_pct": 45.00,
    "planned_start_at": "2026-12-10",
    "actual_start_at": "2026-12-10",           // DATE no MVP
    "start_odometer": null,                     // Futuro
    "actual_end_at": null,
    "end_odometer": null,                       // Futuro
    "notes": "Entrega de 3 veículos",
    "financial_summary": {
      "freight_total": "2500.00",
      "commission_value": "300.00",
      "total_advances": "1125.00",
      "total_fuelings": "850.00",
      "total_expenses": "180.00",
      "total_considered": "1330.00",
      "balance": "-205.00"
    },
    "created_at": "2026-12-02T13:00:00Z",
    "updated_at": "2026-12-10T06:15:00Z"
  }
}
```
> **Removido:** objetos `tractor` e `trailer` (não existem no MVP). `destination` substituído por `destinations` (array).

---

### 2.4 Adiantamentos (`/trips/{trip_id}/advances`)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/trips/{trip_id}/advances` | Listar adiantamentos da viagem |
| POST | `/trips/{trip_id}/advances` | Registrar adiantamento |
| PATCH | `/trips/{trip_id}/advances/{id}` | Atualizar adiantamento |
| DELETE | `/trips/{trip_id}/advances/{id}` | Excluir adiantamento (soft) |

#### `POST /trips/{trip_id}/advances` Request
```json
{
  "amount": "1125.00",
  "description": "Adiantamento inicial (45%)",
  "received_at": "2026-12-10T05:30:00Z",
  "source": "empresa"
}
```
> **Um único adiantamento por viagem, obrigatório (1:1).** `description` opcional. `source` enum sugerido: `empresa`, `pessoal`, `outro`.

---

### 2.5 Abastecimentos (`/trips/{trip_id}/fueling`)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/trips/{trip_id}/fueling` | Listar abastecimentos |
| POST | `/trips/{trip_id}/fueling` | Registrar abastecimento |
| PATCH | `/trips/{trip_id}/fueling/{id}` | Atualizar abastecimento |
| DELETE | `/trips/{trip_id}/fueling/{id}` | Excluir abastecimento |

#### `POST /trips/{trip_id}/fueling` Request
```json
{
  "amount": "450.00",                    // OBRIGATÓRIO
  "fuel_type": "diesel_s10",             // OBRIGATÓRIO: diesel_comum | diesel_s10 | diesel_aditivado | outro
  "liters": "180.500",                   // OPCIONAL
  "odometer": 125890,                    // OPCIONAL (km no hodômetro)
  "station_name": "Posto Shell BR-116",  // OPCIONAL
  "station_city": "Registro - SP",       // OPCIONAL
  "fueled_at": "2026-12-10T10:30:00Z",   // Preenchido automaticamente pelo cliente (auto)
  "notes": "Tanque cheio"                // OPCIONAL
}
```
> **MVP:** `amount` e `fuel_type` obrigatórios. `liters`, `odometer`, `station_name`, `station_city` **não obrigatórios**. `fueled_at` preenchido automaticamente no client-side (data/hora do registro).

---

### 2.6 Despesas (`/trips/{trip_id}/expenses`)

|| Método | Endpoint | Descrição ||
|--------|----------|-----------|
| GET | `/trips/{trip_id}/expenses` | Listar despesas (filtro `?category=toll`) |
| POST | `/trips/{trip_id}/expenses` | Registrar despesa |
| PATCH | `/trips/{trip_id}/expenses/{id}` | Atualizar despesa |
| DELETE | `/trips/{trip_id}/expenses/{id}` | Excluir despesa |

#### Categorias (Enum)
`toll` | `meal` | `lodging` | `maintenance` | `documents` | `other`

> **Categoria `documents`** inclui o antigo C/D (carga/descarga).
> **Cobertura:** `meal` = conta do motorista; `toll`/`lodging`/`maintenance`/`documents` = empresa cobre (lança para prestação de contas).

#### `POST /trips/{trip_id}/expenses` Request
```json
{
  "category": "toll",                    // OBRIGATÓRIO
  "amount": "45.80",                     // OBRIGATÓRIO
  "description": "Pedágio Registro",     // OPCIONAL
  "expense_at": "2026-12-10T11:00:00Z",  // Preenchido automaticamente pelo cliente (auto)
  "city": "Registro - SP",               // OPCIONAL
  "notes": "Eixo extra"                  // OPCIONAL
}
```
> **MVP:** `category` e `amount` obrigatórios. `description`, `city` **não obrigatórios**. `expense_at` preenchido automaticamente no client-side.

---

### 2.7 Anexos (`/trips/{trip_id}/attachments`)

> Upload via **Presigned URL** (recomendado) ou **Multipart Direto**.

#### Fluxo Presigned URL (Recomendado para PWA/Offline)

```mermaid
sequenceDiagram
    participant F as Frontend
    participant B as Backend
    participant S as Storage (S3/MinIO)
    F->>B: POST /attachments/presigned-url {owner_type, owner_id, mime_type, file_size}
    B-->>F: { upload_url, download_url, attachment_id, fields, stored_name }
    F->>S: PUT upload_url (arquivo binário)
    S-->>F: 200 OK
    F->>B: PATCH /attachments/{id}/confirm {status: "uploaded"}
    B-->>F: 200 OK (anexo confirmado)
```

#### Endpoints

|| Método | Endpoint | Descrição ||
|--------|----------|-----------|
| POST | `/trips/{trip_id}/attachments/presigned-url` | Obter URL de upload |
| PATCH | `/trips/{trip_id}/attachments/{id}/confirm` | Confirmar upload concluído |
| GET | `/trips/{trip_id}/attachments` | Listar anexos da viagem |
| GET | `/trips/{trip_id}/attachments/{id}` | Obter URL de download (assinada, expira em 1h) |
| DELETE | `/trips/{trip_id}/attachments/{id}` | Excluir anexo (soft) |

#### `POST /attachments/presigned-url` Request
```json
{
  "owner_type": "fueling",
  "owner_id": "uuid-do-abastecimento",
  "mime_type": "image/jpeg",
  "file_size": 2450000,
  "file_name": "nota_fiscal_123.jpg"
}
```

#### Response
```json
{
  "data": {
    "attachment_id": "uuid-novo",
    "stored_name": "trip_uuid-fueling_1.jpg",
    "upload_url": "https://bucket.s3.region.amazonaws.com/key?X-Amz-Signature=...",
    "download_url": "https://api.acerta.com.br/api/v1/trips/.../attachments/uuid-novo/download",
    "fields": { "key": "uploads/...", "policy": "...", "X-Amz-Credential": "..." },  // se POST policy
    "expires_in": 3600
  }
}
```

> **MIME permitidos:** `image/jpeg`, `image/png`, `image/heic`, `application/pdf` — **NF-e ou cupom fiscal (SAT/NFC-e)**.
> **Naming backend:** `trip_{tripId}_{type}_{seq}.{ext}` (gerado automaticamente, retornado em `stored_name`).
> **Retenção:** 3 meses visualização garantida; arquivamento posterior conforme LGPD.

---

### 2.8 Relatórios (`/trips/{trip_id}/reports`)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/trips/{trip_id}/reports/excel` | Gerar e baixar Excel |
| POST | `/trips/{trip_id}/reports/pdf` | Gerar e baixar PDF |
| GET | `/trips/{trip_id}/reports/status` | Status de geração (se assíncrono) |

#### `POST /reports/excel` / `POST /reports/pdf`
```json
// Request (opcional - opções de formatação)
{
  "include_attachments_index": true,
  "format": "detailed"  // ou "summary"
}
```

#### Response
- **Content-Type**: `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (Excel)
- **Content-Type**: `application/pdf` (PDF)
- **Header**: `Content-Disposition: attachment; filename="prestacao_contas_viagem_uuid_20261202.xlsx"`

> **Conteúdo do relatório:** Dados da viagem, **frota do motorista** (sem placas), breakdown financeiro, índice de anexos.
> **Nota:** Geração síncrona no MVP. Futuro: assíncrona com job + polling/WebSocket.

---

### 2.9 Sincronização Offline (`/sync`)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/sync/batch` | Enviar lote de operações offline (idempotente) |
| GET | `/sync/status` | Verificar conflitos pendentes |

#### `POST /sync/batch` Request
```json
{
  "operations": [
    {
      "id": "uuid-client-1",
      "type": "create",
      "resource": "fueling",
      "trip_id": "uuid-trip",
      "payload": { "amount": "450.00", "liters": "180.500", ... },
      "idempotency_key": "uuid-client-1"
    },
    {
      "id": "uuid-client-2",
      "type": "update",
      "resource": "expense",
      "resource_id": "uuid-expense",
      "payload": { "amount": "50.00" },
      "idempotency_key": "uuid-client-2"
    }
  ]
}
```

#### Response
```json
{
  "data": {
    "results": [
      { "client_id": "uuid-client-1", "status": "created", "server_id": "uuid-server-1" },
      { "client_id": "uuid-client-2", "status": "updated", "server_id": "uuid-expense" }
    ],
    "conflicts": []
  }
}
```

---

## 3. Tipos Compartilhados (TypeScript)

> Gerados automaticamente via **Orval** a partir do OpenAPI do backend.  
> Exemplo do que o frontend consumirá:

```typescript
// Tipos base
interface ApiResponse<T> { data: T; meta?: Record<string, unknown> }
interface ApiError { error: { code: string; message: string; details?: unknown[] } }
interface Paginated<T> { data: T[]; meta: { page: number; page_size: number; total: number } }

// Entidades
interface User {
  id: string;
  email: string;
  full_name: string;
  cpf: string;
  // cnh_number removido do MVP
  default_commission_pct: number;
  default_advance_pct: number;
  fleet_info: string | null;  // Frota para constar no relatório
}

interface Trip {
  id: string;
  origin: string;
  destinations: string[];  // Array: 1º = principal, demais = paradas
  status: 'planned' | 'in_progress' | 'finished' | 'settled' | 'cancelled';
  freight_total: string;  // decimal as string
  commission_pct: number;
  advance_pct: number;
  planned_start_at: string | null;    // DATE (YYYY-MM-DD) no MVP
  actual_start_at: string | null;     // DATE no MVP; futuro: datetime + km
  start_odometer: number | null;      // Futuro
  actual_end_at: string | null;       // DATE no MVP; futuro: datetime + km
  end_odometer: number | null;        // Futuro
  notes: string | null;               // Observações livres
  // tractor/trailer removidos do MVP
  financial_summary: TripFinancialSummary;
  created_at: string;
  updated_at: string;
}

interface TripFinancialSummary {
  freight_total: string;
  commission_value: string;
  total_advances: string;
  total_fuelings: string;
  total_expenses: string;
  total_considered: string;
  balance: string;
}

interface Advance {
  id: string;
  trip_id: string;
  amount: string;
  description: string | null;
  received_at: string;
  source: string | null;
}

interface Fueling {
  id: string;
  trip_id: string;
  amount: string;                    // Obrigatório
  fuel_type: 'diesel_comum' | 'diesel_s10' | 'diesel_aditivado' | 'other';  // Obrigatório
  liters: string | null;             // Opcional
  odometer: number | null;           // Opcional (km)
  station_name: string | null;       // Opcional
  station_city: string | null;       // Opcional
  fueled_at: string;                 // Auto-preenchido no client
  notes: string | null;
}

interface Expense {
  id: string;
  trip_id: string;
  category: 'toll' | 'meal' | 'lodging' | 'maintenance' | 'documents' | 'other';
  amount: string;                    // Obrigatório
  description: string | null;        // Opcional
  expense_at: string;                // Auto-preenchido no client
  city: string | null;               // Opcional
  notes: string | null;
}

interface Attachment {
  id: string;
  trip_id: string;
  owner_type: 'advance' | 'fueling' | 'expense' | 'trip';
  owner_id: string;
  file_name: string;
  stored_name: string;        // Nome padronizado: trip_{tripId}_{type}_{seq}.{ext}
  download_url: string;
  mime_type: string;
  file_size: number;
  width: number | null;
  height: number | null;
  uploaded_at: string;
}
```

---

## 4. Validações de Negócio no Backend (Source of Truth)

> Frontend **replica** validações simples para UX, mas backend **é a autoridade**.

| Regra | Onde Validar |
|-------|--------------|
| Não criar despesa/abastecimento/adiantamento em viagem `cancelled`/`settled` | Backend (400/409) |
| `commission_value = freight_total * commission_pct / 100` | Backend (cálculo) |
| `balance = total_advances - (commission_value + total_fuelings + total_expenses)` | Backend (cálculo) |
| Snapshot: `commission_pct` e `advance_pct` fixos na criação da viagem | Backend (model) |
| Upload: max 10MB, MIME permitido (image/*, application/pdf) | Backend + Storage |
| Idempotência: `Idempotency-Key` único por operação | Backend (Redis/DB) |
| Viagem: apenas `planned` → `in_progress` → `finished` → `settled` | Backend (state machine) |

---

## 5. Próximos Passos

1. **Backend** implementa modelos + endpoints prioritários (auth, trips, financial summary).
2. Backend gera `openapi.json` (FastAPI: `app.openapi()`).
3. **Frontend** configura Orval → gera tipos + cliente React Query.
4. Alinhar detalhes: upload (presigned vs multipart), refresh token storage, paginação padrão.
5. Documentar exemplos reais de request/response no `openapi.json` (Pydantic `json_schema_extra`).

---

## 6. Referências Cruzadas

- `03-modelagem-banco.md` — Entidades que fundamentam os recursos.
- `01-regras-de-negocio.md` — Regras que a API deve enforcar.
- `02-requisitos.md` — Requisitos funcionais mapeados para endpoints.
- `04-arquitetura.md` — Comunicação, autenticação, sync offline.
- `08-duvidas-negocio.md` — Campos/endpoints que dependem de validação.