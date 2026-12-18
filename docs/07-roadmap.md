# 07 — Roadmap de Desenvolvimento

> **Status:** Planejamento inicial. Datas são **estimativas relativas** (semanas a partir do início efetivo).  
> Priorização baseada em: **Valor para o motorista** × **Risco técnico** × **Dependências**.

---

## 1. Visão Geral das Fases

| Fase | Nome | Foco | Entregável Principal |
|------|------|------|---------------------|
| **0** | **Fundação** | Setup, docs, arquitetura, CI/CD | Repo pronto para dev, docs aprovadas |
| **1** | **Core MVP — Viagens & Financeiro** | CRUD Viagens, Frete, Adiantamentos, Saldo | Motorista cadastra viagem e vê saldo |
| **2** | **Core MVP — Abastecimentos & Despesas** | Registro detalhado + anexos | Lançamento rápido na estrada |
| **3** | **Core MVP — Relatórios & PWA** | Excel/PDF + Offline + Instalável | Prestação de contas profissional |
| **4** | **Hardening & Lançamento** | Testes, bugs, performance, docs usuário | v1.0 pronta para uso real |
| **5+** | **Evolução Contínua** | Melhorias, multi-motorista, integrações | Backlog priorizado |

---

## 2. Detalhamento por Fase

### Fase 0 — Fundação (Semanas 1-2)
> **Objetivo:** Ambiente dev funcionando, documentação alinhada, pipeline CI/CD.

| Task | Responsável | Critério de Pronto |
|------|-------------|-------------------|
| Scaffold `frontend` (Vite + React + TS + Tailwind + PWA plugin) | Hermes | `npm run dev` roda, PWA installável |
| Scaffold `backend` (FastAPI + SQLAlchemy + Alembic + PostgreSQL) | Backend | `uvicorn` roda, migration inicial |
| `infra/docker-compose.yml` dev (postgres, redis, backend, frontend) | Backend | `docker compose up` sobe tudo |
| Configurar ESLint + Prettier + Husky (frontend) | Hermes | `pre-commit` passa |
| Configurar Ruff/Black + pytest (backend) | Backend | `pre-commit` passa |
| GitHub Actions CI: lint, typecheck, test, build | Ambos | PR roda pipeline |
| Gerar `openapi.json` + configurar Orval no frontend | Backend → Hermes | Tipos TypeScript gerados |
| Definir convenção de commits (Conventional Commits) | Ambos | Documentado no README |
| **Aprovação da documentação** (`docs/00` a `08`) | Ambos | **Gate para Fase 1** |

---

### Fase 1 — Core MVP: Viagens & Financeiro (Semanas 3-5)
> **Objetivo:** Motorista cria viagem, informa frete, registra adiantamentos, vê saldo.

#### Backend (Backend Lead)
| Task | Endpoint/Entidade | Observação |
|------|-------------------|------------|
| Auth: Register/Login/JWT/Refresh | `POST /auth/*` | Access + Refresh (httpOnly cookie) |
|| User Profile (CRUD) | `GET/PATCH /user/profile` | Percentuais padrão, frota |
| Trip CRUD + Status Machine | `POST/GET/PATCH /trips`, `POST /trips/{id}/start|finish|cancel` | Status: planned → in_progress → finished → settled |
| Financial Summary (View/Query) | `GET /trips/{id}/financial-summary` | Cálculo: comissão, total_advances, total_fueling, total_expense, balance |
| Advance CRUD | `POST/GET/PATCH/DELETE /trips/{id}/advances` | Um único por viagem, obrigatório |
| Validações de negócio (snapshot % na viagem) | Service layer | `commission_pct`, `advance_pct` fixos na criação |

#### Frontend (Hermes)
| Task | Tela/Componente | Observação |
|------|-----------------|------------|
| Login/Logout + Auth Provider + Token Management | `LoginPage`, `AuthProvider`, `axios interceptors` | Persistir refresh token |
| TripListPage (lista com filtros, status chips) | `TripListPage`, `TripCard` | Empty state, pull-to-refresh |
|| TripFormPage (criar/editar viagem) | `TripFormPage` | Validação Zod, react-hook-form |
| TripDetailPage (Dashboard da viagem) | `TripDetailPage`, `FinancialSummaryCard` | **Tela principal** — saldo grande, breakdown |
| AdvanceList + AdvanceForm (modal/bottom sheet) | `AdvanceList`, `AdvanceForm` | Registrar o adiantamento da viagem |
| Navegação: Bottom Tab Bar (Viagens, Nova, Config) | `AppLayout`, `BottomNav` | Mobile-first |

#### Integração
| Task | Detalhe |
|------|---------|
| Conectar TripDetail ao `financial-summary` | React Query `useQuery` + invalidação ao criar advance |
| Testar fluxo completo: Criar viagem → Adiantamento → Ver saldo | E2E (Playwright) |

---

### Fase 2 — Core MVP: Abastecimentos & Despesas (Semanas 6-8)
> **Objetivo:** Registro rápido na estrada, com foto do comprovante, offline-capable.

#### Backend
| Task | Endpoint/Entidade |
|------|-------------------|
| Fueling CRUD | `POST/GET/PATCH/DELETE /trips/{id}/fueling` |
| Expense CRUD + Categorias | `POST/GET/PATCH/DELETE /trips/{id}/expenses` |
| Attachment: Presigned URL (S3/MinIO) | `POST /trips/{id}/attachments/presigned-url`, `PATCH /attachments/{id}/confirm` |
| Validações: só permite em `in_progress` | Service layer |

#### Frontend
| Task | Tela/Componente |
|------|-----------------|
|| FuelingList + FuelingForm (BottomSheet) | `FuelingForm` com: valor (obrig), tipo combustível (obrig), litros (opc), km (opc), posto (opc), **câmera/galeria** |
|| ExpenseList + ExpenseForm (BottomSheet) | `ExpenseForm` com: categoria (chips, obrig), valor (obrig), descrição (opc), cidade (opc), **câmera/galeria** |
| Camera/Gallery Hook + Compressão | `useCamera`, `useImageCompression` (canvas → blob < 1MB) |
| Attachment Upload (Presigned URL) | `useAttachmentUpload` com progresso, retry |
| Offline: IndexedDB (Dexie) + Sync Queue | `db.ts`, `SyncProvider`, `useOfflineMutation` |
| Indicador de Sync (badge no header/tab) | `SyncStatusIndicator` |
| Background Sync (Service Worker) | `vite-plugin-pwa` config + `registerSync` |

#### Integração
| Task | Detalhe |
|------|---------|
| Financial Summary atualiza em tempo real (optimistic) | React Query `onMutate` / `onError` / `onSettled` |
| Testar offline: criar abastecimento sem net → voltar online → sync | E2E simulando offline |

---

### Fase 3 — Core MVP: Relatórios & PWA Polish (Semanas 9-11)
> **Objetivo:** Gerar prestação de contas profissional (Excel/PDF), PWA instalável, experiência fluida.

#### Backend
| Task | Endpoint/Entidade |
|------|-------------------|
| Report Excel (openpyxl) | `POST /trips/{id}/reports/excel` |
| Report PDF (ReportLab) | `POST /trips/{id}/reports/pdf` |
|| Template de relatório (cabeçalho, frota do motorista sem placas, tabelas, anexos index) | Service `report_service.py` |
| Otimização: stream response para arquivos grandes | `StreamingResponse` |

#### Frontend
| Task | Tela/Componente |
|------|-----------------|
| ReportPage (botões Excel/PDF, loading, share) | `ReportPage`, `ReportActions` |
| Web Share API (fallback download) | `useShare` hook |
| PWA: Manifest, Icons (192, 512, maskable), Splash screens | `vite-plugin-pwa` config |
| Service Worker: Cache strategies (StaleWhileRevalidate para API GET, CacheFirst para assets) | `workbox` config |
| Install Prompt (custom banner) | `useBeforeInstallPrompt` |
| Offline page / fallback | `offline.html` |
| Acessibilidade: ARIA labels, foco visível, contraste | Auditoria manual + axe-core |
| Tema escuro (opcional MVP) | `ThemeProvider` + Tailwind `dark:` |

#### Integração
| Task | Detalhe |
|------|---------|
| Fluxo completo: Viagem → Lançamentos → Relatório → Compartilhar | E2E Playwright |
| Testar em dispositivos reais (Android Chrome, iOS Safari) | Device lab / TestFlight |

---

### Fase 4 — Hardening & Lançamento v1.0 (Semanas 12-13)
> **Objetivo:** Qualidade de produção, zero bugs conhecidos críticos, docs de usuário.

| Task | Responsável | Critério |
|------|-------------|----------|
| Testes unitários (cobertura > 80% services/hooks) | Ambos | `npm run test:coverage` / `pytest --cov` |
| Testes E2E fluxos críticos (login, viagem, relatório) | Hermes | Playwright CI verde |
| Load test básico (k6/locust) | Backend | 100 req/s sem erros |
| Auditoria segurança (OWASP Top 10, deps audit) | Ambos | `npm audit`, `pip-audit`, headers |
| LGPD: Export/Delete user data endpoints | Backend | `/user/export`, `/user/delete` |
| Documentação de usuário (manual simples, screenshots) | Hermes | `docs/user-guide.md` ou site |
| Deploy Staging (Docker Compose prod-like) | Backend | `infra/docker-compose.prod.yml` |
| Deploy Produção (VPS/Cloud + SSL + Domain) | Backend | `app.acerta.com.br` funcionando |
| **Lançamento para motorista piloto** | Ambos | Feedback real |

---

### Fase 5+ — Evolução Contínua (Backlog Priorizado)

| Épico | Histórias Principais | Prioridade |
|-------|---------------------|------------|
| **Multi-motorista / Empresa (Fase 2)** | Convite, papéis (admin/motorista), dashboard gestor, relatórios gerenciais | Alta (pós-validação MVP) |
| **Integrações Externas (Fase 2)** | Roteirização (OSRM/Google), pedágios (Sem Parar/ConectCar), combustível (Petrobras/Ipiranga), OCR notas fiscais | Média (quando parcerias) |
| **Analytics Pessoal** | Gráficos: consumo médio, custo por km, evolução mensal | Baixa |
| **Backup/Restore** | Export JSON completo, import, criptografia local | Baixa |
| **Notificações** | Push: lembrete de documento vencendo, sync falhou | Baixa |
| **Internacionalização** | pt-BR / en-US / es-ES | Baixa |

---

## 3. Marcos (Milestones)

| Marco | Descrição | Target (semanas) |
|-------|-----------|------------------|
| **M0** | Docs aprovadas, CI/CD verde, dev environment up | Fim Semana 2 |
| **M1** | Viagem + Adiantamento + Saldo funcionando (online) | Fim Semana 5 |
| **M2** | Abastecimento + Despesa + Anexo + Offline funcionando | Fim Semana 8 |
| **M3** | Relatório Excel/PDF + PWA instalável | Fim Semana 11 |
| **M4** | v1.0 em produção, motorista piloto usando | Fim Semana 13 |

---

## 4. Riscos e Mitigações

| Risco | Probabilidade | Impacto | Mitigação |
|-------|---------------|---------|-----------|
| Regras financeiras mudam após validação | Alta | Médio | Snapshot % na viagem; financial service isolado; testes de regressão |
| Offline sync complexo (conflitos) | Média | Alto | Começar simples (last-write-wins + notificação); iterar |
| Upload de fotos grande em 3G/4G instável | Alta | Médio | Compressão client-side (max 1MB), presigned URL, retry exponencial |
| iOS PWA limitações (Background Sync não suportado < 16.4) | Média | Médio | Fallback: sync ao abrir app; avisar usuário; documentar |
| Backend atrasa endpoints necessários | Média | Alto | Mock MSW no frontend para desenvolver UI em paralelo |
| Motorista não valida regras a tempo | Média | Alto | Protótipo de cálculos no frontend (simulado) para validar juntos |

---

## 5. Capacidade e Alocação (Sugestão)

| Papel | Fases 0-1 | Fases 2-3 | Fase 4 | Contínuo |
|-------|-----------|-----------|--------|----------|
| **Backend (Você)** | 100% | 100% | 100% | 100% |
| **Frontend (Hermes)** | 100% | 100% | 100% | 100% |

> **Nota:** Como equipe de 2, **pair programming** em integrações críticas (auth, sync, relatórios) reduz retrabalho.  
> **Definição de Pronto (DoD)** por task: código + testes + lint + doc (se API) + deploy staging OK.

---

## 6. Referências Cruzadas

- `00-visao-geral.md` — Escopo MVP vs Futuro.
- `02-requisitos.md` — Requisitos que viram tasks.
- `04-arquitetura.md` — Decisões técnicas que guiam implementação.
- `05-api.md` — Contratos a implementar por fase.
- `08-duvidas-negocio.md` — Bloqueadores que podem atrasar fases.