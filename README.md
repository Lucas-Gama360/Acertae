# Acertaê

> **Sistema de gestão de viagens e prestação de contas para motoristas cegonheiros**  
> *Centralize suas viagens, controle financeiro e gere relatórios profissionais — tudo no celular.*

---

## 📋 Sobre o Projeto

O **Acertaê** nasceu da necessidade real de um motorista cegonheiro que hoje controla tudo em planilhas: fretes, adiantamentos, abastecimentos, despesas, comprovantes. O objetivo é transformar esse processo manual em uma **PWA (Progressive Web App)** simples, confiável e que funcione offline — direto no celular, na boleia do caminhão.

### Para quem é?
- **MVP**: Motorista cegonheiro individual (primeiro usuário real).
- **Futuro**: Outros motoristas cegonheiros e, eventualmente, transportadoras que queiram padronizar a prestação de contas.

> **Sem integração com transportadoras no MVP.** O sistema é do motorista, para o motorista.

---

## ✨ Funcionalidades Principais (MVP)

| Área | O que faz |
|------|-----------|
| **Viagens** | Cadastro completo: origem, destino, veículos (cavalo + carreta), frete, datas, km. |
| **Financeiro** | Frete total, comissão (%), adiantamentos (múltiplos), cálculo automático de saldo. |
| **Abastecimentos** | Valor, litros, km, tipo de combustível, posto, **foto do comprovante**. |
| **Despesas** | Categorizadas (pedágio, refeição, hospedagem, manutenção, documentos, outras), **foto do comprovante**. |
| **Anexos** | Câmera ou galeria → upload automático → vinculado ao lançamento. |
| **Saldo em tempo real** | `Saldo = Adiantamentos - (Comissão + Abastecimentos + Despesas)` — sempre visível. |
| **Relatórios** | **Excel** (para conferir) e **PDF** (para entregar) — prestação de contas profissional. |
| **Offline-first** | Registra tudo sem internet; sincroniza quando volta o sinal. |
| **PWA Instalável** | "Instalar" no Android/iOS → ícone na tela inicial, sem loja de apps. |

---

## 🏗️ Arquitetura & Stack

```
┌─────────────────┐     HTTPS/REST      ┌─────────────────┐
│   FRONTEND      │ ◄─────────────────► │    BACKEND      │
│  (PWA Mobile)   │                     │    (API)        │
├─────────────────┤                     ├─────────────────┤
│ React 18 + TS   │                     │ FastAPI + Python│
│ Vite + Tailwind │                     │ PostgreSQL 15+  │
│ Zustand +       │                     │ SQLAlchemy 2.0  │
│ TanStack Query  │                     │ Alembic         │
│ Dexie (IndexedDB)│                    │ openpyxl /      │
│ Workbox (SW)    │                     │ ReportLab       │
└─────────────────┘                     └─────────────────┘
         │                                       │
         ▼                                       ▼
   IndexedDB                               PostgreSQL
   (Offline)                               (Persistência)
                                            │
                                            ▼
                                     S3 / MinIO / Local
                                     (Anexos/Comprovantes)
```

### Tecnologias Definidas

| Camada | Stack |
|--------|-------|
| **Frontend** | React 18, TypeScript, Vite, Tailwind CSS, PWA (vite-plugin-pwa) |
| **Backend** | Python 3.11+, FastAPI, PostgreSQL 15+, SQLAlchemy 2.0, Alembic |
| **Infra** | Docker, Docker Compose |
| **Relatórios** | openpyxl (Excel), ReportLab (PDF) |
| **Offline** | IndexedDB (Dexie.js), Service Worker (Workbox), Background Sync API |

---

## 📁 Estrutura do Repositório

```text
Acertaê/
├── frontend/          # Aplicação React (PWA)
├── backend/           # API FastAPI
├── docs/              # Documentação técnica
│   ├── 00-visao-geral.md
│   ├── 01-regras-de-negocio.md
│   ├── 02-requisitos.md
│   ├── 03-modelagem-banco.md
│   ├── 04-arquitetura.md
│   ├── 05-api.md
│   ├── 06-planilha-atual.md
│   ├── 07-roadmap.md
│   └── 08-duvidas-negocio.md
├── infra/
│   └── docker-compose.yml
├── .gitignore
├── AGENTS.md          # Instruções para agentes de IA
└── README.md
```

---

## 🚀 Como Rodar (Desenvolvimento)

> **Pré-requisitos:** Docker + Docker Compose, Node.js 20+, Python 3.11+ (para dev local sem Docker).

### Com Docker (Recomendado)

```bash
# Subir tudo (PostgreSQL, Redis, Backend, Frontend)
cd infra
docker compose up -d

# Frontend: http://localhost:5173
# Backend API: http://localhost:8000
# Docs API (Swagger): http://localhost:8000/docs
```

### Desenvolvimento Local (Sem Docker)

```bash
# Backend
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # configurar DATABASE_URL, JWT_SECRET, etc.
alembic upgrade head
uvicorn app.main:app --reload

# Frontend (novo terminal)
cd frontend
npm install
cp .env.example .env  # configurar VITE_API_BASE_URL
npm run dev
```

---

## 📚 Documentação Técnica

Todos os documentos estão em `/docs`:

| Arquivo | Descrição |
|---------|-----------|
| `00-visao-geral.md` | Propósito, problema, solução, stack, divisão de responsabilidades |
| `01-regras-de-negocio.md` | Regras financeiras, operacionais, cálculos (pendentes validação) |
| `02-requisitos.md` | Requisitos funcionais (RF) e não funcionais (RNF) com rastreabilidade |
| `03-modelagem-banco.md` | Modelagem conceitual (ERD, tabelas, campos, índices) |
| `04-arquitetura.md` | Arquitetura geral, frontend structure, comunicação, infra, segurança |
| `05-api.md` | Contratos de API propostos (endpoints, payloads, tipos TypeScript) |
| `06-planilha-atual.md` | Análise da planilha Excel atual do motorista |
| `07-roadmap.md` | Fases, tasks, marcos, riscos, alocação |
| `08-duvidas-negocio.md` | Lista consolidada de dúvidas para validar com o motorista |

---

## 👥 Divisão de Responsabilidades

| Papel | Responsável | Escopo |
|-------|-------------|--------|
| **Documentação, Frontend, UX, Integração** | **Hermes (este agente)** | `frontend/`, `docs/`, contratos de API, PWA, mobile-first |
| **Backend, Banco, Regras Financeiras, API** | **Desenvolvedor Principal (você)** | `backend/`, `infra/`, modelos, migrações, regras de negócio |

> **Regra de Ouro:** Hermes **não mexe em `backend/`** sem autorização. Não implementa regras financeiras sem aprovação. Sugestões de backend são bem-vindas como **propostas**.

---

## 🗺️ Roadmap Resumido

| Fase | Entregável | Target |
|------|------------|--------|
| **0** | Fundação: docs aprovadas, CI/CD, dev env | Semanas 1-2 |
| **1** | Viagens + Adiantamentos + Saldo (online) | Semanas 3-5 |
| **2** | Abastecimentos + Despesas + Anexos + Offline | Semanas 6-8 |
| **3** | Relatórios Excel/PDF + PWA Polish | Semanas 9-11 |
| **4** | Hardening, Testes, Deploy Produção v1.0 | Semanas 12-13 |

Ver [`docs/07-roadmap.md`](docs/07-roadmap.md) para detalhes.

---

## ❓ Dúvidas em Aberto (Bloqueadores)

Principais itens que precisam de validação com o motorista **antes de codificar regras financeiras**:

1. **Frete é bruto ou líquido?** (Define se comissão é custo ou já descontada)
2. **Comissão entra no "Total Considerado"?** (Muda fórmula do saldo)
3. **% Comissão (12%) e % Adiantamento (45%) são fixos?**
4. **O que significa a coluna "C/D" na planilha?**
5. **Modelo de relatório da transportadora** (se houver).

Ver [`docs/08-duvidas-negocio.md`](docs/08-duvidas-negocio.md) para lista completa (40+ itens).

---

## 🤝 Contribuindo

Este é um projeto **privado/educacional** no momento.  
Se quiser discutir ideias ou sugerir melhorias, abra uma *issue* ou chame no chat.

---

## 📄 Licença

Proprietário — Todos os direitos reservados.  
Desenvolvido para uso do motorista piloto e evolução futura.

---

## 📞 Contato

- **Desenvolvedor Backend / Product Owner**: *Você* 😉
- **Frontend & Documentação**: Hermes Agent (este agente)

---

> *"Da planilha para o app — sem perder a conta, nem o comprovante."*