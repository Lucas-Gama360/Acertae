# 00 — Visão Geral do Acertaê

## Propósito

O **Acertaê** é um **SaaS de gestão de viagens e prestação de contas** para motoristas cegonheiros — profissionais que transportam veículos em caminhões cegonha.

O objetivo é **centralizar a gestão financeira das viagens**, substituindo ou facilitando o processo atualmente realizado por meio de planilhas individuais, proporcionando uma experiência móvel, simples e confiável.

O motorista se cadastra na plataforma, paga uma **assinatura mensal** e gerencia suas próprias viagens, abastecimentos, despesas, adiantamentos e relatórios de prestação de contas.

---

## Problema Atual

- Motoristas utilizam planilhas pessoais (Excel, Google Sheets, papel) para controlar fretes, adiantamentos, abastecimentos e despesas.
- Processo manual, propenso a erros, perda de comprovantes e dificuldade de auditoria.
- Não há padronização: cada motorista organiza suas informações de forma diferente.
- Geração de relatórios de prestação de contas é trabalhosa e demorada.

---

## Solução Proposta

Uma **Progressive Web App (PWA)** desenvolvida em **React + TypeScript + Vite + Tailwind CSS**, com backend em **FastAPI + PostgreSQL**, que permite:

- Cadastrar e acompanhar viagens.
- Registrar frete total, adiantamentos, abastecimentos e despesas.
- Anexar notas fiscais, recibos e comprovantes via câmera/galeria do celular.
- Acompanhar saldo financeiro em tempo real.
- Gerar relatórios de prestação de contas em **Excel** e **PDF**.
- Funcionar offline (PWA) para registro durante a viagem, sincronizando quando houver conexão.
- Autenticação com **JWT** e cobrança recorrente via **assinatura mensal**.

---

## Evolução do Produto: Três Fases Evolutivas

> **Decisão estratégica:** O Acertaê evolui em três fases. A arquitetura deve considerar as fases futuras sem comprometer a simplicidade da Fase 1. Cada fase deve ser implementável independentemente, sem refatoração massiva da anterior.

### Fase 1 — MVP SaaS: Motoristas Individuais (Foco Atual)

Inicialmente, o sistema será um **SaaS para motoristas cegonheiros individuais**:

- Cada motorista se cadastra e paga uma **assinatura mensal** (Stripe / Mercado Pago).
- Cada motorista gerencia **apenas suas próprias** viagens, abastecimentos, despesas e adiantamentos.
- Isolamento de dados por `user_id` em todas as entidades.
- Sem empresas, sem painel administrativo, sem multi-tenancy.
- Relatórios individuais em Excel e PDF.
- PWA offline-first.
- Auth com JWT.

### Fase 2 — Empresas (Futuro)

No futuro, o Acertaê poderá se transformar em uma solução contratada por empresas de transporte:

- Empresas se cadastram e contratam motoristas.
- Motoristas podem ser vinculados a empresas (convite/aceite).
- Painel administrativo para empresas verem gastos de todos os motoristas vinculados.
- `company_id` em todas as entidades (multi-tenancy).
- RBAC: `driver`, `company_admin`, `super_admin`.
- Relatórios gerenciais consolidados por empresa.

### Fase 3 — IA (Futuro)

- Estimativa de custos de viagem baseada em histórico.
- Detecção de discrepâncias entre estimado e gasto real.
- Análise preditiva.

---

## Orientações Arquiteturais para a Evolução

A Fase 1 deve ser **simples e funcional**, focada no motorista individual pagando assinatura. A arquitetura deve permitir a evolução para as fases seguintes sem refatoração massiva:

- **UUID + user_id**: Identificadores não sequenciais e isolamento por usuário desde o início (facilita adicionar `company_id` depois sem quebrar IDs).
- **Soft delete**: `deleted_at` em todas as entidades (LGPD, recuperação, auditoria).
- **TIMESTAMPTZ**: Timestamps com fuso horário em todas as tabelas.
- **Sem `company_id` na Fase 1**: Não adicionar multi-tenancy agora. A coluna pode ser adicionada posteriormente como `nullable` quando a Fase 2 for aprovada.
- **Sem RBAC na Fase 1**: Apenas usuário comum. Papéis (`driver`, `company_admin`, `super_admin`) são Fase 2.
- **Assinatura na Fase 1**: Tabela `Subscription` com plano, status e ID do provedor de pagamento (Stripe/Mercado Pago).

> **Princípio fundamental:** Construir um MVP simples e funcional para motoristas individuais, mas sem tomar decisões que impeçam a evolução para SaaS empresarial e, depois, IA.

---

## Público-Alvo

| Fase | Público |
|------|---------|
| **Fase 1 — MVP SaaS** | Motorista cegonheiro individual (cadastra e paga assinatura) |
| **Fase 2 — Empresas** | Empresas/transportadoras que contratam motoristas |
| **Fase 3 — IA** | Motoristas e empresas que usam predição de custos |

> **Importante:** Não há integração ou parceria confirmada com nenhuma transportadora. O sistema não pressupõe acesso a sistemas de empresas.

---

## Funcionalidades Principais (MVP - Fase 1)

1. **Autenticação** — Cadastro, login, logout, JWT (Access + Refresh Token).
2. **Assinatura** — Plano mensal, cobrança recorrente (Stripe/Mercado Pago), status ativo/cancelado.
3. **Gestão de Viagens** — Cadastro, edição, listagem e status (planejada, em andamento, finalizada, cancelada).
4. **Frete e Adiantamentos** — Registro do valor total do frete (bruto) e do adiantamento recebido (obrigatório, exatamente um por viagem).
5. **Abastecimentos** — Registro de cada abastecimento (valor, tipo de combustível, comprovante opcional; litros, km, posto e data/hora **não obrigatórios** — data/hora preenchidas automaticamente).
6. **Despesas** — Registro de outras despesas (pedágio, refeição, hospedagem, manutenção, documentos, outras) com categorização; descrição opcional; cidade **não obrigatória**.
7. **Anexos** — Captura de foto ou upload de comprovantes (opcional no MVP).
8. **Saldo Financeiro** — Cálculo automático: `Saldo = Adiantamentos - (Comissão + Abastecimentos + Despesas)`. O sistema informa apenas se o saldo é **negativo, neutro ou positivo**; o motorista trata o acerto com o patrão.
9. **Relatórios** — Exportação para Excel e PDF da prestação de contas da viagem. Inclui dados da viagem e **frota do motorista** (informada no cadastro); **sem placas de veículos**.
10. **PWA/Offline** — Funcionamento offline com sincronização posterior.

---

## Fora do Escopo do MVP (Fase 1)

- Gestão de empresas, painel administrativo, multi-tenancy — **Fase 2**.
- RBAC (`driver`, `company_admin`, `super_admin`) — **Fase 2**.
- Convite/vinculação de motorista a empresa — **Fase 2**.
- IA, estimativa de custos, detecção de discrepâncias — **Fase 3**.
- Integração com sistemas de transportadoras (TMS, ERPs) — **Fase 2**.
- Controle de manutenção preventiva do veículo.
- Roteirização ou GPS — **Fase 2 (integrações externas)**.
- Gestão de documentos do veículo/motorista (CNH, CRLV, ANTT) — **CNH não necessária no MVP**.
- Notificações push (pode ser avaliado pós-MVP).
- Multi-idioma / multi-moeda.
- Cadastro de veículos (cavalo/carreta) — **não influencia no acerto; não necessário no MVP**.

---

## Princípios de Design

- **Mobile-first**: Interface pensada primariamente para celular (dedo grande, uso com uma mão, luz solar).
- **Simplicidade**: Fluxos curtos, poucos toques para registrar uma despesa/abastecimento.
- **Confiabilidade**: Dados não se perdem; funcionamento offline; sincronização transparente.
- **Acessibilidade**: Contraste adequado, tamanhos de toque, suporte a leitores de tela.
- **Privacidade**: Dados do motorista pertencem a ele; sem compartilhamento não autorizado.

---

## Stack Tecnológica

| Camada | Tecnologias |
|--------|-------------|
| **Frontend** | React 18+, TypeScript, Vite, Tailwind CSS, PWA (Workbox/Vite PWA Plugin) |
| **Backend** | Python 3.11+, FastAPI, PostgreSQL 15+, SQLAlchemy 2.0, Alembic |
| **Pagamentos** | Stripe e/ou Mercado Pago (assinatura mensal) |
| **Infra** | Docker, Docker Compose |
| **Relatórios** | openpyxl (Excel), ReportLab (PDF) |

---

## Estrutura do Repositório

```text
Acertaê/
├── frontend/          # Aplicação React (PWA)
├── backend/           # API FastAPI
├── docs/              # Documentação técnica (este diretório)
├── infra/             # Docker Compose, configs de infra
├── .gitignore
├── AGENTS.md          # Instruções para agentes de IA
└── README.md
```

---

## Referências Cruzadas

- `01-regras-de-negocio.md` — Regras de negócio, incluindo assinatura e fases.
- `02-requisitos.md` — Requisitos funcionais e não funcionais por fase.
- `03-modelagem-banco.md` — Entidades e tabelas do banco (incluindo `Subscription`).
- `04-arquitetura.md` — Stack, padrões, infraestrutura e ADR log.
- `05-api.md` — Contratos de API.
- `07-roadmap.md` — Cronograma por fase evolutiva.
- `08-duvidas-negocio.md` — Pontos em aberto para validação (assinatura, Fase 2, Fase 3).
- `09-fases-evolutivas.md` — Detalhamento das três fases e critérios de transição.
