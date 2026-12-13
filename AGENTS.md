# AGENTS.md — Instruções para agentes de IA (Acertaê)

## 1. Identificação do projeto

- **Nome:** Acertaê.
- **Responsável pelo projeto:** Lucas Gabriel (Lucas-Gama360).
- **Responsável pelas decisões técnicas, arquiteturais e de negócio:** Lucas Gabriel.
- **Agente de apoio à documentação:** Hermes (auxilia na organização e redação; não assume responsabilidade).

Lucas Gabriel é o responsável pelas decisões. Não atribua autoria de decisões técnicas ao agente.

## 2. Contexto

O Acertaê é um sistema de gestão de viagens e prestação de contas para motoristas cegonheiros, substituindo controles manuais em planilhas por uma PWA acessível pelo celular, com suporte offline e geração de relatórios (Excel/PDF).

- Público-alvo inicial: motoristas cegonheiros individuais (MVP/Etapa 1).
- Visão futura: plataforma para empresas/transportadoras (Etapa 2), sem comprometer a simplicidade do MVP.
- Stack: Frontend React + TypeScript + Vite + Tailwind (PWA); Backend Python + FastAPI; PostgreSQL; SQLAlchemy + Alembic; Docker.

Consulte `docs/00-visao-geral.md`, `docs/01-regras-de-negocio.md`, `docs/02-requisitos.md` e `docs/04-arquitetura.md` para detalhes. Não invente informações.

## 3. Inicialização obrigatória

Antes de executar qualquer tarefa:
1. Ler este `AGENTS.md`.
2. Ler `docs/README.md`.
3. Consultar os documentos pertinentes à tarefa.
4. Consultar os ADRs relacionados (`docs/adrs/README.md`).

## 4. Regras de atuação

- Não inventar regras de negócio.
- Não considerar ADRs com status "Proposto" como decisões aprovadas.
- Não modificar decisões sem autorização de Lucas Gabriel.
- Não alterar arquivos fora do escopo autorizado.
- Explicar alterações importantes.
- Priorizar código organizado, manutenível e boas práticas.
- Não adicionar dependências sem necessidade justificada.

## 5. Documentação

- Manter a documentação atualizada.
- Registrar decisões arquiteturais importantes via ADRs (`docs/adrs/README.md`).
- Manter referências técnicas organizadas (`docs/referencias-tecnicas/`).

## 6. Desenvolvimento

- Respeitar a arquitetura e as tecnologias documentadas.
- Não implementar funcionalidades fora do escopo aprovado (MVP/Etapa 1).
- Em caso de dúvidas ou conflitos, perguntar antes de assumir.

## 7. Finalização

Ao concluir uma tarefa, apresentar:
- Arquivos criados e modificados.
- Testes realizados.
- Pendências e decisões que precisam da aprovação de Lucas Gabriel.