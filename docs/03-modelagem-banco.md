# 03 — Modelagem Conceitual do Banco de Dados

> **Status:** Proposta conceitual atualizada conforme regras confirmadas (`01-regras-de-negocio.md`).  
> **Não implementar** sem alinhamento com o desenvolvedor backend.  
> Serve como base para discussão e definição dos modelos SQLAlchemy/Alembic.

---

## 1. Visão Geral das Entidades (MVP - Etapa 1)

```mermaid
erDiagram
    USER ||--o{ TRIP : owns
    TRIP ||--o{ ADVANCE : has
    TRIP ||--o{ FUELING : has
    TRIP ||--o{ EXPENSE : has
    TRIP ||--o{ ATTACHMENT : has
    FUELING ||--o{ ATTACHMENT : has
    EXPENSE ||--o{ ATTACHMENT : has
    ADVANCE ||--o{ ATTACHMENT : has
```

> **Nota:** Entidades `VehicleTractor` e `VehicleTrailer` **removidas do MVP** (confirmado: não influenciam no acerto). Podem ser adicionadas na Etapa 2 se houver necessidade de gestão de frota.

---

## 2. Entidades Principais (MVP)

### 2.1 User (Motorista)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| id | UUID | PK | Identificador único |
| email | VARCHAR(255) | UK, NOT NULL | Login único |
| password_hash | VARCHAR(255) | NOT NULL | Hash bcrypt/argon2 |
| full_name | VARCHAR(255) | NOT NULL | Nome completo |
| cpf | VARCHAR(14) | UK, NOT NULL | CPF formatado (000.000.000-00) — **criptografado em repouso** |
| phone | VARCHAR(20) | | WhatsApp/contato |
| avatar_url | VARCHAR(500) | | Foto de perfil (opcional) |
| default_commission_pct | DECIMAL(5,2) | DEFAULT 12.00 | % comissão padrão |
| default_advance_pct | DECIMAL(5,2) | DEFAULT 45.00 | % adiantamento padrão |
| fleet_info | TEXT | | **Frota do motorista** (texto livre/lista simples para constar no relatório) |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT now() | |
| updated_at | TIMESTAMPTZ | NOT NULL, DEFAULT now() | |
| deleted_at | TIMESTAMPTZ | | Soft delete (LGPD) |

> **Removidos do MVP:** `cnh_number`, `cnh_category`, `cnh_expiry` (confirmado: não necessários).

---

### 2.2 Trip (Viagem)

|| Campo | Tipo | Constraints | Descrição ||
|-------|------|-------------|-----------|
| id | UUID | PK | |
| user_id | UUID | FK → User, NOT NULL | |
| origin | VARCHAR(255) | NOT NULL | Cidade/Estado origem |
| **destinations** | **JSONB / TEXT** | **NOT NULL** | **Lista de destinos (cidade/estado). O primeiro é o destino principal; demais são paradas de entrega.** |
| status | VARCHAR(20) | NOT NULL, DEFAULT 'planned' | planned, in_progress, finished, settled, cancelled |
| freight_total | DECIMAL(12,2) | NOT NULL | **Valor bruto do frete** |
| commission_pct | DECIMAL(5,2) | NOT NULL, DEFAULT 12.00 | % comissão desta viagem (snapshot) |
| advance_pct | DECIMAL(5,2) | NOT NULL, DEFAULT 45.00 | % adiantamento padrão desta viagem (snapshot) |
| planned_start_at | DATE | | Previsão de saída (apenas data no MVP) |
| actual_start_at | DATE | | Início real (apenas data no MVP; futuro: TIMESTAMPTZ + km) |
| start_odometer | INTEGER | | Km inicial (hodômetro) — **futuro** |
| actual_end_at | DATE | | Fim real (apenas data no MVP; futuro: TIMESTAMPTZ + km) |
| end_odometer | INTEGER | | Km final (hodômetro) — **futuro** |
| notes | TEXT | | Observações livres, breve detalhamento |
| created_at | TIMESTAMPTZ | DEFAULT now() | |
| updated_at | TIMESTAMPTZ | DEFAULT now() | |
| deleted_at | TIMESTAMPTZ | | Soft delete |

> **Snapshot de percentuais:** `commission_pct` e `advance_pct` ficam na viagem para garantir que alterações futuras nos padrões do usuário não afetem viagens passadas.
>
> **MVP:** Apenas `DATE` para `actual_start_at` / `actual_end_at`. Futuro: `TIMESTAMPTZ` + campos de hodômetro.
>
> **Múltiplos destinos:** Campo `destinations` armazena array JSON `["São Paulo/SP", "Campinas/SP", "Ribeirão Preto/SP"]`.

---

### 2.3 Advance (Adiantamento)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| id | UUID | PK | |
| trip_id | UUID | FK → Trip, NOT NULL | |
| amount | DECIMAL(12,2) | NOT NULL | Valor recebido |
| description | VARCHAR(255) | | Ex: "Adiantamento inicial", "Complemento em Ribeirão Preto" |
| received_at | TIMESTAMPTZ | NOT NULL | Data/hora do recebimento (informada pelo usuário) |
| source | VARCHAR(50) | | `empresa`, `pessoal`, `outro` (enum sugerido) |
| created_at | TIMESTAMPTZ | DEFAULT now() | |
| updated_at | TIMESTAMPTZ | DEFAULT now() | |
| deleted_at | TIMESTAMPTZ | | Soft delete |

> **Múltiplos adiantamentos permitidos** por viagem (1:N). Não há mínimo nem máximo.

---

### 2.4 Fueling (Abastecimento)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| id | UUID | PK | |
| trip_id | UUID | FK → Trip, NOT NULL | |
| amount | DECIMAL(12,2) | NOT NULL | Valor total (R$) — **obrigatório** |
| fuel_type | VARCHAR(20) | NOT NULL | `diesel_comum`, `diesel_s10`, `diesel_aditivado`, `outro` — **obrigatório** |
| liters | DECIMAL(8,3) | | Litros (3 casas decimais) — **opcional** |
| odometer | INTEGER | | Km no momento — **opcional** |
| station_name | VARCHAR(255) | | Nome do posto — **opcional** |
| station_city | VARCHAR(100) | | Cidade do posto — **opcional** |
| fueled_at | TIMESTAMPTZ | NOT NULL | Data/hora do abastecimento — **preenchida automaticamente** (client-side) |
| notes | TEXT | | Observações |
| created_at | TIMESTAMPTZ | DEFAULT now() | |
| updated_at | TIMESTAMPTZ | DEFAULT now() | |
| deleted_at | TIMESTAMPTZ | | Soft delete |

> **Regra:** Só pode ser criado em viagem com `status = 'in_progress'`.

---

### 2.5 Expense (Despesa)

|| Campo | Tipo | Constraints | Descrição ||
|-------|------|-------------|-----------|
| id | UUID | PK | |
| trip_id | UUID | FK → Trip, NOT NULL | |
| category | VARCHAR(20) | NOT NULL | `toll`, `meal`, `lodging`, `maintenance`, `documents`, `other` |
| amount | DECIMAL(12,2) | NOT NULL | Valor (R$) — **obrigatório** |
| description | VARCHAR(255) | | Detalhes — **opcional** |
| expense_at | TIMESTAMPTZ | NOT NULL | Data/hora da despesa — **preenchida automaticamente** (client-side) |
| city | VARCHAR(100) | | Cidade onde ocorreu — **opcional** |
| notes | TEXT | | |
| created_at | TIMESTAMPTZ | DEFAULT now() | |
| updated_at | TIMESTAMPTZ | DEFAULT now() | |
| deleted_at | TIMESTAMPTZ | | Soft delete |

> **Categoria `documents`** inclui o antigo C/D (carga/descarga).
> **Regra:** Só pode ser criado em viagem com `status = 'in_progress'`.
> **Cobertura:** `meal` = conta do motorista; `toll`/`lodging`/`maintenance`/`documents` = empresa cobre (lança para prestação de contas).

---

### 2.6 Attachment (Anexo/Comprovante)

|| Campo | Tipo | Constraints | Descrição ||
|-------|------|-------------|-----------|
| id | UUID | PK | |
| trip_id | UUID | FK → Trip, NOT NULL | Viagem dona do anexo (para galeria unificada) |
| owner_type | VARCHAR(20) | NOT NULL | `advance`, `fueling`, `expense`, `trip` |
| owner_id | UUID | NOT NULL | ID da entidade dona (polimórfico) |
| file_name | VARCHAR(255) | NOT NULL | Nome original |
| **stored_name** | **VARCHAR(255)** | **NOT NULL** | **Nome padronizado: `trip_{tripId}_{type}_{seq}.{ext}`** |
| stored_path | VARCHAR(500) | NOT NULL | Caminho/key no storage (S3, MinIO, filesystem) |
| mime_type | VARCHAR(100) | NOT NULL | `image/jpeg`, `image/png`, `image/heic`, `application/pdf` — **NF-e ou cupom fiscal (SAT/NFC-e)** |
| file_size | INTEGER | NOT NULL | Tamanho em bytes |
| width | INTEGER | | Para imagens |
| height | INTEGER | | Para imagens |
| uploaded_at | TIMESTAMPTZ | DEFAULT now() | |
| deleted_at | TIMESTAMPTZ | | Soft delete |

> **Polimorfismo:** `owner_type` + `owner_id` permitem anexar comprovante a qualquer entidade.
> **Índice composto:** `(owner_type, owner_id)` para buscas rápidas.
> **Storage:** Backend define provedor (S3, MinIO, local). Frontend recebe URL assinada para upload/download.
> **Opcional no MVP** para todos os tipos.
> **Retenção:** 3 meses visualização garantida; arquivamento posterior conforme LGPD.

---

## 3. Views / Cálculos Derivados (Para API)

> Não são tabelas, mas agregações que a API deve expor.

### 3.1 TripFinancialSummary (Resumo Financeiro da Viagem)

```sql
-- Conceitual (implementar como query ou materialized view)
SELECT
  t.id AS trip_id,
  t.freight_total,
  t.commission_pct,
  (t.freight_total * t.commission_pct / 100) AS commission_value,
  t.advance_pct,
  (t.freight_total * t.advance_pct / 100) AS suggested_advance,
  COALESCE(SUM(a.amount), 0) AS total_advances,
  COALESCE(SUM(f.amount), 0) AS total_fuelings,
  COALESCE(SUM(e.amount), 0) AS total_expenses,
  (t.freight_total * t.commission_pct / 100) + COALESCE(SUM(f.amount), 0) + COALESCE(SUM(e.amount), 0) AS total_considered,
  COALESCE(SUM(a.amount), 0) - ((t.freight_total * t.commission_pct / 100) + COALESCE(SUM(f.amount), 0) + COALESCE(SUM(e.amount), 0)) AS balance
FROM trip t
LEFT JOIN advance a ON a.trip_id = t.id AND a.deleted_at IS NULL
LEFT JOIN fueling f ON f.trip_id = t.id AND f.deleted_at IS NULL
LEFT JOIN expense e ON e.trip_id = t.id AND e.deleted_at IS NULL
WHERE t.deleted_at IS NULL
GROUP BY t.id;
```

---

## 4. Índices Sugeridos

| Tabela | Índice | Motivo |
|--------|--------|--------|
| trip | (user_id, status, created_at DESC) | Listagem de viagens do usuário |
| trip | (user_id, planned_start_at) | Filtro por período |
| advance | (trip_id, received_at) | Listagem ordenada |
| fueling | (trip_id, fueled_at) | Listagem ordenada |
| fueling | (trip_id, odometer) | Cálculo consumo (futuro) |
| expense | (trip_id, expense_at) | Listagem ordenada |
| expense | (trip_id, category) | Agrupamento por categoria |
| attachment | (owner_type, owner_id) | Buscar anexos de uma entidade |
| attachment | (trip_id, uploaded_at) | Galeria da viagem |

---

## 5. Considerações de Modelagem

### 5.1 Soft Delete
Todas as entidades principais têm `deleted_at` (TIMESTAMPTZ NULL). Queries padrão filtram `WHERE deleted_at IS NULL`. Permite recuperação e auditoria.

### 5.2 Timestamps
`created_at` (imutável) e `updated_at` (atualizado em cada UPDATE) em todas as tabelas. Gerenciados pelo SQLAlchemy (event listeners) ou triggers no banco.

### 5.3 UUID vs BIGINT
**UUID** escolhido para:
- IDs não sequenciais (segurança/privacidade)
- Facilita sincronização offline (client gera ID local)
- Compatível com PWA/IndexedDB

### 5.4 Precisão Monetária
- `DECIMAL(12,2)` para valores em reais (até 99.999.999,99).
- `DECIMAL(8,3)` para litros (até 99.999,999 L).
- `DECIMAL(5,2)` para percentuais (até 999,99%).

### 5.5 Enum vs Tabela de Referência
- `Trip.status`: Enum no banco (CHECK constraint) — valores fixos.
- `Expense.category`: Enum no banco — valores controlados.
- `Fueling.fuel_type`: Enum ou VARCHAR com CHECK — pode expandir.
- `Advance.source`: VARCHAR com CHECK sugerido (`empresa`, `pessoal`, `outro`).

### 5.6 Polimorfismo em Attachment
Alternativa: tabelas separadas (`advance_attachment`, `fueling_attachment`, etc.).  
**Decisão:** Tabela única com `owner_type` + `owner_id` é mais simples para:
- Galeria unificada da viagem
- Upload genérico no frontend
- Menos migrations futuras

### 5.7 Preparação para Etapa 2 (Empresa) — **Não Implementar Agora**

> **Documentado para reversibilidade:** Se a Etapa 2 for confirmada, as seguintes mudanças seriam necessárias:

| Mudança | Descrição |
|---------|-----------|
| `company_id` em `User` | FK para `Company` (nullable — motorista pode ser independente) |
| Nova tabela `Company` | id, name, cnpj, logo_url, settings, created_at, deleted_at |
| Nova tabela `CompanyMember` | company_id, user_id, role (`admin`, `driver`), status (`invited`, `active`), joined_at |
| `Trip.company_id` | FK nullable (viagem pode ser individual ou da empresa) |
| RBAC | Políticas baseadas em `CompanyMember.role` |
| Isolamento de dados | Row-level security ou query filters por `company_id` |

**Princípio:** Não criar essas tabelas/campos no MVP. Manter modelagem limpa. Documentar aqui para quando/ se a Etapa 2 for aprovada.

---

## 6. Próximos Passos (Backend)

1. Validar esta modelagem com o desenvolvedor backend.
2. Ajustar campos conforme regras de negócio confirmadas (`01-regras-de-negocio.md`).
3. Gerar models SQLAlchemy 2.0 (Declarative + Mapped).
4. Criar primeira migration Alembic (baseline).
5. Definir estratégia de storage para anexos (S3/MinIO/local).
6. Definir autenticação (JWT) e tabela de refresh tokens (se necessário).

---

## 7. Referências Cruzadas

- `01-regras-de-negocio.md` — Regras que originam estes campos.
- `02-requisitos.md` — Requisitos funcionais mapeados para entidades.
- `05-api.md` — Contratos de API baseados nestas entidades.
- `08-duvidas-negocio.md` — Campos que dependem de validação (resolvidos).