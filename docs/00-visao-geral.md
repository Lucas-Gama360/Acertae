# 00 — Visão Geral do Acertaê

## Propósito

O **Acertaê** é um sistema de gestão de viagens e prestação de contas desenvolvido inicialmente para **motoristas cegonheiros** — profissionais que transportam veículos em caminhões cegonha.

O objetivo é **centralizar a gestão financeira das viagens**, substituindo ou facilitando o processo atualmente realizado por meio de planilhas individuais, proporcionando uma experiência móvel, simples e confiável.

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

---

## Evolução do Produto: Duas Etapas Principais

> **Decisão estratégica:** O Acertaê terá duas etapas de evolução. A arquitetura deve considerar a Etapa 2 sem comprometer a simplicidade da Etapa 1.

### Etapa 1 — MVP para Motoristas Individuais (Foco Atual)

Inicialmente, o sistema será desenvolvido para que motoristas cegonheiros possam utilizar individualmente a plataforma para:

- Gerenciar suas viagens.
- Registrar fretes e adiantamentos.
- Controlar despesas e abastecimentos.
- Anexar comprovantes.
- Acompanhar seus acertos financeiros.
- Gerar relatórios em Excel e PDF.

O motorista será responsável por inserir e acompanhar suas próprias informações.

### Etapa 2 — Plataforma para Empresas (Visão de Longo Prazo)

No futuro, o Acertaê poderá se transformar também em uma solução contratada por empresas de transporte:

- Cadastrar e gerenciar seus motoristas.
- Acompanhar as viagens realizadas por cada motorista.
- Visualizar despesas, abastecimentos e adiantamentos.
- Consultar os acertos financeiros individuais.
- Ter um painel administrativo com indicadores consolidados.
- Planejar viagens e estimar seus custos com base em integrações externas.

Também estão previstas:
- Integrações com APIs externas para estimar combustível, pedágios, distâncias, rotas e outros custos.
- Digitalização inteligente de documentos via OCR (notas fiscais, recibos, comprovantes).

---

## Orientações Arquiteturais para a Evolução

Embora as funcionalidades empresariais **não façam parte do MVP**, a arquitetura deve considerar essa possibilidade de evolução:

- **Separação de dados**: Como isolar dados de diferentes empresas/usuários futuramente (ex: `company_id`, multi-tenancy).
- **Permissões e níveis de acesso**: RBAC simples que suporte `driver`, `company_admin`, `super_admin`.
- **Vinculação motorista-empresa**: Um motorista deve poder usar o sistema individualmente e, futuramente, ser vinculado a uma empresa (convite/aceite).
- **Relatórios**: Evoluir de relatórios individuais para relatórios gerenciais consolidados.
- **Integrações externas**: Arquitetura de serviços/plugins para APIs de roteirização, pedágio, combustível, OCR.
- **Reversibilidade**: Se a Etapa 2 for abandonada, a documentação deve poder ser revertida ao escopo do MVP sem refatoração massiva.

> **Princípio fundamental:** Construir um MVP simples e funcional, mas sem tomar decisões arquiteturais que dificultem transformar o Acertaê em uma plataforma empresarial no futuro.

---

## Público-Alvo

| Fase | Público |
|------|---------|
| **MVP (Etapa 1)** | Motorista cegonheiro individual (primeiro usuário) |
| **Pós-MVP** | Outros motoristas cegonheiros |
| **Futuro (Etapa 2)** | Empresas/transportadoras que queiram padronizar a prestação de contas de seus motoristas |

> **Importante:** Não há integração ou parceria confirmada com nenhuma transportadora. O sistema não pressupõe acesso a sistemas de empresas.

---

## Funcionalidades Principais (MVP - Etapa 1)

1. **Gestão de Viagens** — Cadastro, edição, listagem e status (planejada, em andamento, finalizada, cancelada).
2. **Frete e Adiantamentos** — Registro do valor total do frete (bruto) e dos adiantamentos recebidos (múltiplos, opcionais).
3. **Abastecimentos** — Registro de cada abastecimento (valor, tipo de combustível, comprovante opcional; litros, km, posto e data/hora **não obrigatórios** — data/hora preenchidas automaticamente).
4. **Despesas** — Registro de outras despesas (pedágio, refeição, hospedagem, manutenção, documentos, outras) com categorização; descrição opcional; cidade **não obrigatória**.
5. **Anexos** — Captura de foto ou upload de comprovantes (opcional no MVP).
6. **Saldo Financeiro** — Cálculo automático: `Saldo = Adiantamentos - (Comissão + Abastecimentos + Despesas)`. O sistema informa apenas se o saldo é **negativo, neutro ou positivo**; o motorista trata o acerto com o patrão.
7. **Relatórios** — Exportação para Excel e PDF da prestação de contas da viagem. Inclui dados da viagem e **frota do motorista** (informada no cadastro); **sem placas de veículos**.
8. **PWA/Offline** — Funcionamento offline com sincronização posterior.

---

## Fora do Escopo do MVP

- Gestão de frota ou múltiplos motoristas (painel administrativo) — **Etapa 2**.
- Integração com sistemas de transportadoras (TMS, ERPs) — **Etapa 2**.
- Controle de manutenção preventiva do veículo.
- Roteirização ou GPS — **Etapa 2 (integrações externas)**.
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