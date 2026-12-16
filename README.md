# Acertaê

**Sistema de gestão de viagens e prestação de contas para motoristas cegonheiros.**

O Acertaê é uma aplicação web em desenvolvimento que tem como objetivo simplificar o controle financeiro de motoristas cegonheiros, centralizando viagens, adiantamentos, abastecimentos, despesas e comprovantes em um único lugar.

A proposta é substituir controles manuais em planilhas por uma solução digital, acessível pelo celular, com geração de relatórios e suporte ao uso offline.

---

## Sobre o projeto

O projeto surgiu da necessidade de tornar mais simples e organizado o processo de prestação de contas de motoristas cegonheiros.

Atualmente, muitas dessas informações são controladas manualmente, dificultando a consulta de valores, o acompanhamento das despesas e a organização dos comprovantes.

O Acertaê busca resolver esse problema por meio de uma aplicação intuitiva, com foco em mobilidade, organização financeira e confiabilidade dos dados.

**Público-alvo inicial:** motoristas cegonheiros individuais (Fase 1 — MVP SaaS com assinatura mensal).

**Visão futura:** expansão em três fases evolutivas — Fase 1: MVP SaaS para motoristas individuais com assinatura; Fase 2: plataforma para empresas/transportadoras com multi-tenancy; Fase 3: recursos de IA para estimativa de custos e detecção de discrepâncias.

## Funcionalidades planejadas

- **Gestão de viagens:** cadastro e acompanhamento de viagens.
- **Controle de adiantamentos:** registro de um ou mais adiantamentos por viagem.
- **Abastecimentos:** registro de abastecimentos, valores e tipos de combustível.
- **Despesas:** lançamento e categorização de gastos durante as viagens.
- **Comprovantes:** possibilidade de anexar documentos e fotos aos lançamentos.
- **Controle financeiro:** cálculo automático do saldo da viagem.
- **Relatórios:** geração de arquivos Excel e PDF para conferência e prestação de contas.
- **PWA:** possibilidade de instalação no celular e acesso às funcionalidades offline.

## Tecnologias

O projeto utiliza tecnologias modernas para desenvolvimento de aplicações web e APIs.

| Camada | Tecnologias |
|---|---|
| Frontend | React, TypeScript, Vite e Tailwind CSS |
| Backend | Python e FastAPI |
| Banco de dados | PostgreSQL |
| ORM | SQLAlchemy |
| Migrações | Alembic |
| Infraestrutura | Docker e Docker Compose |
| Relatórios | openpyxl e ReportLab |
| PWA e offline | IndexedDB, Dexie.js e Service Worker |

## Arquitetura

A aplicação segue uma arquitetura separada entre frontend e backend, utilizando uma API REST para comunicação.

- **Frontend:** responsável pela interface, experiência do usuário e funcionalidades da PWA.
- **Backend:** responsável pelas regras de negócio, processamento dos dados e comunicação com o banco.
- **Banco de dados:** responsável pela persistência das informações.
- **Armazenamento de arquivos:** destinado aos comprovantes e demais anexos.

Essa separação permite organizar melhor o desenvolvimento e facilita a manutenção e evolução do sistema.

## Regras financeiras

O sistema considera os seguintes elementos no controle financeiro de cada viagem:

- Frete e comissão.
- Adiantamentos recebidos.
- Abastecimentos.
- Demais despesas.

A regra de cálculo do saldo é:

```text
Saldo = Adiantamentos - (Comissão + Abastecimentos + Despesas)
```

Os percentuais de comissão e adiantamento são configuráveis, permitindo que o motorista adapte o sistema às condições de suas viagens.

O Acertaê tem como objetivo organizar e apresentar as informações financeiras, sem gerenciar diretamente pagamentos ou cobranças entre motorista e transportadora.

## Estrutura do projeto

```text
Acertaê/
├── frontend/
├── backend/
├── docs/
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
├── AGENTS.md
└── README.md
```

A pasta `docs/` reúne a documentação do projeto, incluindo requisitos, regras de negócio, modelagem do banco de dados, arquitetura, contratos da API e planejamento das fases de desenvolvimento.

## Desenvolvimento

O Acertaê é um projeto idealizado e desenvolvido por mim, com o objetivo de aplicar e aprofundar conhecimentos em desenvolvimento de software, especialmente na construção de aplicações web e APIs.

Durante o desenvolvimento, ferramentas de inteligência artificial podem ser utilizadas como apoio à documentação, organização e produtividade. As decisões técnicas e regras de negócio são acompanhadas e validadas durante o desenvolvimento do projeto.

## Status do projeto

<text>Em desenvolvimento — fase de planejamento e estruturação.</text>

As funcionalidades descritas representam o escopo planejado para o MVP e não significam necessariamente que já estejam implementadas.

## Objetivos de aprendizado

Além de solucionar um problema real, o projeto também é uma oportunidade de aprofundar conhecimentos em:

- Desenvolvimento de APIs REST.
- Modelagem e gerenciamento de bancos de dados relacionais.
- Implementação de regras de negócio.
- Integração entre frontend e backend.
- Geração e manipulação de arquivos.
- Containerização com Docker.
- Desenvolvimento de aplicações web progressivas (PWA).

---

**Acertaê — Da planilha para o app, sem perder a conta nem o comprovante.**