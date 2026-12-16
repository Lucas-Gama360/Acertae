# 09 — Fases Evolutivas do Acertaê

> **Status:** Documento dedicado ao detalhamento das três fases evolutivas do produto.
> Define o escopo de cada fase, critérios de transição e decisões arquiteturais necessárias.

---

## Visão Geral das Três Fases

| Fase | Nome | Foco | Público | Status |
|------|------|------|---------|--------|
| **Fase 1** | MVP SaaS | Motorista individual paga assinatura mensal e gerencia suas próprias viagens | Motoristas cegonheiros individuais | **Em andamento** |
| **Fase 2** | Empresas | Empresas contratam motoristas, painel administrativo, multi-tenancy | Empresas/transportadoras + motoristas vinculados | Futuro |
| **Fase 3** | IA | Estimativa de custos, detecção de discrepâncias, análise preditiva | Motoristas e empresas da Fase 2 | Futuro |

---

## Fase 1 — MVP SaaS (Foco Atual)

### 1.1 Escopo

- **Cadastro e login** de motorista individual (email + senha, JWT).
- **Assinatura mensal** (Stripe / Mercado Pago) — obrigatório para usar a plataforma.
- **Viagens:** CRUD completo, status machine (planned → in_progress → finished → settled/cancelled).
- **Financeiro:** Frete bruto, comissão (snapshot), adiantamentos (múltiplos), abastecimentos, despesas, saldo.
- **Anexos:** Comprovantes opcionais (foto/PDF), presigned URL.
- **Relatórios:** Excel e PDF por viagem.
- **Offline:** PWA com IndexedDB, sincronização quando online.
- **Isolamento de dados:** `user_id` em todas as entidades.

### 1.2 O que NÃO está na Fase 1

- Empresas, `company_id`, multi-tenancy.
- Painel administrativo, RBAC (`driver`, `company_admin`, `super_admin`).
- Convite/vinculação de motorista a empresa.
- IA, estimativa de custos, detecção de discrepâncias.
- Integrações externas (TMS, ERP, tag de pedágio, OCR).
- CNH, CRLV, ANTT, cavalo/carreta.

### 1.3 Critérios para Avançar para a Fase 2

- [ ] Funcionalidades da Fase 1 estáveis e em uso por motoristas individuais.
- [ ] Cobrança por assinatura funcionando em produção (Stripe/Mercado Pago).
- [ ] Pelo menos N motoristas pagantes (métrica a definir com o negócio).
- [ ] Demanda confirmada de empresas para contratar motoristas via plataforma.
- [ ] Arquitetura validada para adicionar `company_id` sem refatorar modelos existentes.

### 1.4 Decisões Arquiteturais da Fase 1

| Decisão | Escolha | Justificativa |
|---------|---------|---------------|
| Identificador | UUID | Não sequencial, facilita offline e futura adição de `company_id` |
| Isolamento | `user_id` em todas as tabelas | Simples, direto, sem multi-tenancy agora |
| Soft delete | `deleted_at` em todas as tabelas | LGPD, recuperação, auditoria |
| Timestamps | `created_at` / `updated_at` + `deleted_at` | Padrão em todas as entidades |
| Pagamento | Stripe / Mercado Pago | Provedores de assinatura recorrente no Brasil |
| Armazenamento anexos | S3 / MinIO / local | Presigned URL para upload |
| Sem `company_id` | Não adicionado | Evita complexidade desnecessária na Fase 1 |
| Sem RBAC | Apenas usuário comum | Papéis são Fase 2 |

---

## Fase 2 — Empresas (Futuro)

### 2.1 Escopo

- **Empresas** se cadastram e contratam motoristas.
- **Motoristas** podem ser vinculados a empresas (convite/aceite).
- **Painel administrativo** para empresas verem gastos de todos os motoristas vinculados.
- **`company_id`** em todas as entidades (multi-tenancy).
- **RBAC:** `driver`, `company_admin`, `super_admin`.
- **Relatórios gerenciais** consolidados por empresa/período/motorista.
- **Cobrança empresarial:** Planos diferentes para empresas.

### 2.2 Critérios para Avançar para a Fase 3

- [ ] Funcionalidades da Fase 2 estáveis e em uso por empresas.
- [ ] Multi-tenancy validado em produção (isolamento de dados por empresa).
- [ ] Demanda por predição de custos e detecção de discrepâncias.
- [ ] Dados históricos suficientes para treinar modelos de IA.

### 2.3 Decisões Arquiteturais da Fase 2

| Decisão | Escolha | Justificativa |
|---------|---------|---------------|
| Multi-tenancy | Shared DB + `company_id` + RLS | Simples, custo baixo, migração fácil |
| Tabela Company | Nova tabela `Company` | Dados da empresa contratante |
| Tabela CompanyMember | Nova tabela `CompanyMember` | Vinculação motorista-empresa com papel |
| RBAC | `driver`, `company_admin`, `super_admin` | Controle de acesso por papel |
| `company_id` nullable | Sim | Motorista pode ser independente (Fase 1) ou vinculado (Fase 2) |
| Viagens antigas | Mantêm `company_id = NULL` | Histórico pessoal não é migrado |

---

## Fase 3 — IA (Futuro)

### 3.1 Escopo

- **Estimativa de custos de viagem** baseada em histórico do motorista.
- **Detecção de discrepâncias** entre estimado e gasto real.
- **Análise preditiva** de rotas, horários e fornecedores.

### 3.2 Critérios para Implementar

- [ ] Fase 2 estável com dados históricos suficientes.
- [ ] Demanda validada de usuários para recursos preditivos.
- [ ] Infraestrutura para processamento de IA/ML disponível.

### 3.3 Decisões Arquiteturais da Fase 3

| Decisão | Escolha | Justificativa |
|---------|---------|---------------|
| Estimativa de custos | Campo `estimated_costs` (JSON) em `Trip` | Flexível, permite evoluir o schema |
| Comparação estimado vs real | Snapshot de `actual_costs` | Permite calcular discrepância |
| Alerta de discrepância | Campo `discrepancy_flag` booleano | Notificação simples ao usuário |
| Histórico de estimativas | Tabela `CostEstimate` | Rastreamento de estimativas ao longo do tempo |

---

## Princípio de Evolução

> A documentação e o código da Fase 1 devem permanecer **autossuficientes e limpos**. Tudo referente à Fase 2 e Fase 3 está isolado em seções claramente marcadas como "não implementar ainda". Se a Fase 2 ou Fase 3 for abandonada, a documentação da Fase 1 não precisa ser revertida — basta ignorar as seções futuras.

---

## Referências Cruzadas

- `00-visao-geral.md` — Visão das três fases evolutivas.
- `01-regras-de-negocio.md` — Regras de negócio por fase (incluindo assinatura na Fase 1).
- `02-requisitos.md` — Requisitos funcionais e não funcionais por fase.
- `03-modelagem-banco.md` — Entidades e tabelas (incluindo `Subscription`, preparação para Fase 2 e 3).
- `04-arquitetura.md` — Stack, padrões, infraestrutura e ADR log.
- `07-roadmap.md` — Cronograma de implementação por fase.
- `08-duvidas-negocio.md` — Pontos em aberto para validação.
