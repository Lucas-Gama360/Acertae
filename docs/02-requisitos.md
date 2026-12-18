# 02 — Requisitos do Acertaê

> **Status:** Consolidado com base nas regras de negócio confirmadas (`01-regras-de-negocio.md`).  
> **Legenda:** 🟢 **MVP (Fase 1)** | 🟡 **Pós-MVP** | 🔵 **Fase 2 (Empresa)** | 🔴 **Não fará / Fora de escopo**

---

## 1. Requisitos Funcionais (RF)

### 1.1 Autenticação e Usuário

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-AUTH-01 | Login com email e senha (JWT Access + Refresh Token) | 🟢 | httpOnly cookie para refresh |
| RF-AUTH-02 | Logout com revogação de refresh token | 🟢 | Blocklist em Redis |
| RF-AUTH-03 | Perfil do usuário: visualizar e editar (nome, telefone, % comissão padrão, % adiantamento padrão, frota) | 🟢 | CPF somente leitura (LGPD) |
| RF-AUTH-04 | Alteração de senha | 🟢 | |
| RF-AUTH-05 | Recuperação de senha (e-mail) | 🟡 | Pós-MVP |
| RF-AUTH-06 | Registro de novo usuário (auto-cadastro) | 🟡 | MVP: admin cria; futuro: self-register |
| RF-AUTH-07 | **Fase 2:** Convite de motorista para empresa, aceite, vinculação | 🔵 | Multi-tenancy, RBAC |
| RF-AUTH-08 | **Fase 2:** Papéis: `driver`, `company_admin`, `super_admin` | 🔵 | |

---

### 1.2 Viagens (Trips)

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-TRIP-01 | Listar viagens com paginação, filtros (status, período, busca texto) | 🟢 | Pull-to-refresh |
|| RF-TRIP-02 | Criar viagem: origem, **destinos (lista — primeiro é principal)**, frete bruto, % comissão, % adiantamento, data prevista (opcional), observações | 🟢 | Snapshot dos % na criação |
| RF-TRIP-03 | Editar viagem (apenas se `status = planned`) | 🟢 | |
| RF-TRIP-04 | Iniciar viagem: define `actual_start_at` (data), status → `in_progress` | 🟢 | MVP: apenas data; futuro: hora + km |
| RF-TRIP-05 | Finalizar viagem: define `actual_end_at` (data), status → `finished` | 🟢 | MVP: apenas data; futuro: hora + km |
| RF-TRIP-06 | Cancelar viagem (soft delete) | 🟢 | Apenas `planned` ou `in_progress` |
| RF-TRIP-07 | Visualizar detalhe da viagem + resumo financeiro (dashboard) | 🟢 | Tela principal |
| RF-TRIP-08 | **Fase 2:** Seleção de cavalo/carreta (entidades VehicleTractor/Trailer) | 🔵 | Não no MVP |
| RF-TRIP-09 | **Fase 2:** Histórico de troca de veículo durante a viagem | 🔵 | |
| RF-TRIP-10 | **Fase 2:** Viagem com múltiplos fretes (carregamento fracionado) | 🔵 | |

---

### 1.3 Adiantamentos (Advances)

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-ADV-01 | Listar adiantamentos da viagem | 🟢 | |
| RF-ADV-02 | Registrar adiantamento: valor, descrição (opcional), data/hora recebimento, fonte (empresa/pessoal/outro) | 🟢 | Um único por viagem, obrigatório |
| RF-ADV-03 | Editar adiantamento | 🟢 | |
| RF-ADV-04 | Excluir adiantamento (soft delete) | 🟢 | |
| RF-ADV-05 | Anexar comprovante ao adiantamento (opcional) | 🟢 | Presigned URL |
| RF-ADV-06 | **Fase 2:** Solicitação formal de complemento (workflow empresa → motorista) | 🟡 | |

---

### 1.4 Abastecimentos (Fueling)

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-FUEL-01 | Listar abastecimentos da viagem | 🟢 | |
| RF-FUEL-02 | Registrar abastecimento: **valor (obrigatório), tipo combustível (obrigatório)**, litros (opcional), km (opcional), posto (opcional), observações | 🟢 | Data/hora automática |
| RF-FUEL-03 | Editar abastecimento | 🟢 | |
| RF-FUEL-04 | Excluir abastecimento (soft delete) | 🟢 | |
| RF-FUEL-05 | Anexar comprovante (câmera/galeria) — opcional | 🟢 | Compressão < 1MB |
| RF-FUEL-06 | **Fase 2:** Cálculo de consumo médio (km/L) — requer km + litros | 🟡 | |
| RF-FUEL-07 | **Fase 2:** Integração com tag de combustível / API postos | 🔵 | |

---

### 1.5 Despesas (Expenses)

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-EXP-01 | Listar despesas da viagem (filtro por categoria) | 🟢 | |
| RF-EXP-02 | Registrar despesa: **categoria (obrigatória), valor (obrigatório)**, descrição (opcional), cidade (opcional), observações | 🟢 | Data/hora automática |
| RF-EXP-03 | Editar despesa | 🟢 | |
| RF-EXP-04 | Excluir despesa (soft delete) | 🟢 | |
| RF-EXP-05 | Anexar comprovante (câmera/galeria) — opcional | 🟢 | Compressão < 1MB |
|| RF-EXP-06 | Categorias: `toll`, `meal`, `lodging`, `maintenance`, `documents`, `other` | 🟢 | `documents` inclui ex-C/D; **cobertura: meal=motorista; toll/lodging/maintenance/documents=empresa** |
| RF-EXP-07 | **Fase 2:** Limite diário (diária) por categoria com alerta | 🟡 | |
| RF-EXP-08 | **Fase 2:** Integração tag pedágio (Sem Parar, ConectCar, Veloe) | 🔵 | |

---

### 1.6 Anexos / Comprovantes (Attachments)

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-ATT-01 | Upload via Presigned URL (S3/MinIO/local) | 🟢 | Fluxo: request URL → upload → confirm |
| RF-ATT-02 | Captura direta pela câmera (WebRTC / MediaDevices API) | 🟢 | PWA mobile |
| RF-ATT-03 | Seleção da galeria (File API) | 🟢 | |
|| RF-ATT-04 | Compressão client-side (canvas → blob, max 1MB, JPEG 0.8 quality) | 🟢 | Essencial para 3G/4G |
|| RF-ATT-05 | Listar anexos da viagem / de uma entidade específica | 🟢 | Galeria unificada |
|| RF-ATT-06 | Download via URL assinada (expira em 1h) | 🟢 | |
|| RF-ATT-07 | Excluir anexo (soft delete) | 🟢 | |
|| RF-ATT-08 | **Naming convention backend**: `trip_{tripId}_{type}_{seq}.{ext}` (auto) | 🟢 | Padronização automática |
|| RF-ATT-09 | **Retenção**: 3 meses visualização garantida; arquivamento LGPD posterior | 🟢 | Configurável |
|| RF-ATT-10 | **Fase 2:** OCR em notas fiscais / recibos (extração automática de valor, data, CNPJ) | 🔵 | |

---

### 1.7 Resumo Financeiro / Saldo (Financial Summary)

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-FIN-01 | Exibir saldo em tempo real na viagem: `Saldo = Adiantamentos - (Comissão + Abastecimentos + Despesas)` | 🟢 | Card principal no dashboard |
| RF-FIN-02 | Breakdown: Comissão (valor + %), Total Adiantamentos, Total Abastecimentos, Total Despesas, Total Considerado, Saldo | 🟢 | |
| RF-FIN-03 | Indicador visual: **Negativo (vermelho), Neutro (cinza), Positivo (verde)** | 🟢 | Sem gerenciar acerto |
| RF-FIN-04 | Atualização otimista (optimistic UI) ao lançar/editar/excluir itens | 🟢 | React Query `onMutate` |
| RF-FIN-05 | **Fase 2:** Histórico de acertos (settled) com data, valor liquidado | 🟡 | |

---

### 1.8 Relatórios (Reports)

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-REP-01 | Gerar relatório Excel (.xlsx) da prestação de contas | 🟢 | openpyxl |
| RF-REP-02 | Gerar relatório PDF (.pdf) da prestação de contas | 🟢 | ReportLab |
|| RF-REP-03 | Conteúdo: dados viagem, frota do motorista (sem placas), breakdown financeiro, índice de anexos | 🟢 | **Sem assinatura digital; sem modelo padrão transportadora** |
| RF-REP-04 | Download direto (Content-Disposition attachment) | 🟢 | |
| RF-REP-05 | Web Share API (compartilhar nativo) com fallback download | 🟢 | |
| RF-REP-06 | **Fase 2:** Relatório gerencial consolidado (empresa: todos motoristas, período, indicadores) | 🔵 | |
| RF-REP-07 | **Fase 2:** Modelo personalizável de relatório (layout transportadora) | 🔵 | |

---

### 1.9 Offline / PWA

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-OFF-01 | Funcionamento offline: criar/editar viagens, adiantamentos, abastecimentos, despesas, anexos | 🟢 | IndexedDB (Dexie.js) |
| RF-OFF-02 | Fila de sincronização (sync queue) com idempotency keys | 🟢 | Background Sync API |
| RF-OFF-03 | Indicador de status de sync (badge: pendente, sincronizando, ok, erro) | 🟢 | Header / Tab bar |
| RF-OFF-04 | Resolução de conflitos: "last write wins" + notificação ao usuário | 🟢 | Timestamp client + server |
| RF-OFF-05 | Service Worker: cache app shell (CacheFirst), cache API GET (StaleWhileRevalidate) | 🟢 | Workbox |
| RF-OFF-06 | PWA instalável: manifest, icons (192, 512, maskable), splash screens | 🟢 | vite-plugin-pwa |
| RF-OFF-07 | Página offline amigável | 🟢 | |
| RF-OFF-08 | **iOS:** Fallback sync ao abrir app (Background Sync não suportado < 16.4) | 🟢 | Documentar limitação |

---

### 1.10 Configurações / Settings

| ID | Requisito | Prioridade | Observação |
|----|-----------|------------|------------|
| RF-SET-01 | Alterar % comissão padrão e % adiantamento padrão | 🟢 | Afeta apenas viagens futuras |
| RF-SET-02 | Gerenciar frota (lista simples de veículos para constar no relatório) | 🟢 | Texto livre, opcional |
| RF-SET-03 | Tema: claro / escuro / sistema | 🟡 | Tailwind `dark:` |
| RF-SET-04 | Exportar dados do usuário (JSON) — LGPD | 🟡 | |
| RF-SET-05 | Excluir conta (anonymize + soft delete) — LGPD | 🟡 | |
| RF-SET-06 | **Fase 2:** Configurações de empresa (nome, CNPJ, logo, motoristas) | 🔵 | |

---

## 2. Requisitos Não Funcionais (RNF)

| ID | Requisito | Categoria | Critério de Aceite |
|----|-----------|-----------|-------------------|
| RNF-01 | **Mobile-first**: UI otimizada para 360px-420px width, touch targets ≥ 48dp | Usabilidade | Testes em device real |
| RNF-02 | **Performance**: First Contentful Paint < 1.5s, TTI < 3s em 3G | Performance | Lighthouse CI ≥ 90 |
| RNF-03 | **Offline-first**: 100% das operações de escrita funcionam offline | Confiabilidade | E2E simulando offline |
| RNF-04 | **Segurança**: HTTPS obrigatório, JWT RS256/HS256, refresh rotation, rate limiting | Segurança | OWASP Top 10 cobertos |
| RNF-05 | **LGPD**: Consentimento, direito à exclusão, portabilidade, logs sem PII | Conformidade | Auditoria manual |
| RNF-06 | **Acessibilidade**: WCAG 2.1 AA (contraste, foco, ARIA, leitores de tela) | Acessibilidade | axe-core CI |
| RNF-07 | **Escalabilidade Backend**: Stateless, horizontal scaling ready, connection pooling | Arquitetura | k6 100 req/s sem erros |
| RNF-08 | **Observabilidade**: Logs estruturados (JSON), métricas Prometheus, tracing OpenTelemetry | Operação | Dashboards Grafana |
| RNF-09 | **Backup/Recovery**: PostgreSQL point-in-time recovery, testes de restore mensais | Operação | RPO < 1h, RTO < 4h |
| RNF-10 | **Compatibilidade**: Android Chrome ≥ 100, iOS Safari ≥ 15.4 (PWA), Desktop Chrome/Firefox/Edge | Compatibilidade | BrowserStack / device lab |
| RNF-11 | **Armazenamento anexos**: S3/MinIO compatível, versioning, lifecycle policy | Infra | |
| RNF-12 | **Internacionalização**: i18n ready (pt-BR baseline), estrutura para en/es | Produto | react-i18next ou similar |
| RNF-13 | **Testabilidade**: Cobertura unit > 80% (services/hooks), E2E fluxos críticos | Qualidade | CI gate |
| RNF-14 | **Documentação**: OpenAPI 3.1 gerado pelo FastAPI, Orval para tipos TS | DevEx | Sempre sincronizado |

---

## 3. Rastreabilidade: Requisitos ↔ Regras de Negócio

| Requisito | Regra de Negócio (01-regras-de-negocio.md) |
|-----------|--------------------------------------------|
| RF-TRIP-02, RF-TRIP-04, RF-TRIP-05 | Seção 3.1 (Status), 3.2 (Dados da Viagem) |
| RF-ADV-02 | Seção 6 (Adiantamentos), 2.2 (Adiantamento Sugerido) |
| RF-FUEL-02 | Seção 4 (Abastecimentos) |
| RF-EXP-02, RF-EXP-06 | Seção 5 (Despesas) |
| RF-FIN-01, RF-FIN-02, RF-FIN-03 | Seção 2.3, 2.4, 2.5 (Cálculos, Saldo) |
| RF-REP-03 | Seção 8 (Relatórios) |
| RF-AUTH-03 | Seção 9 (Usuário) |
| RF-OFF-01 a RF-OFF-08 | Arquitetura offline-first (04-arquitetura.md) |

---

## 4. Fora do Escopo (Explícito)

|| Item | Motivo ||
|------|--------|
| Cadastro de veículos (cavalo/carreta) no MVP | Não influencia no acerto; confirmado com motorista |
| CNH, CRLV, ANTT no MVP | Não necessário para prestação de contas |
| Integração com transportadoras (TMS/ERP) | Sem parceria confirmada; Fase 2 |
| Roteirização / GPS | Fase 2 (integrações externas) |
| Manutenção preventiva do veículo | Fora do escopo financeiro |
| Multi-idioma / multi-moeda no MVP | Complexidade desnecessária |
| Notificações push no MVP | Pode ser avaliado pós-MVP |
| Assinatura digital no relatório | **Não no MVP** (confirmado: não necessário) |
| Modelo padrão transportadora | **Não no MVP** (confirmado: não existe) |
| OCR de comprovantes | Fase 2 |

---

## 5. Referências Cruzadas

- `00-visao-geral.md` — Visão das três fases evolutivas.
- `01-regras-de-negocio.md` — Fonte das regras.
- `03-modelagem-banco.md` — Entidades que suportam estes requisitos.
- `04-arquitetura.md` — Decisões técnicas para implementar.
- `05-api.md` — Contratos de endpoints.
- `06-planilha-atual.md` — Origem histórica.
- `07-roadmap.md` — Cronograma de implementação por fase.
- `08-duvidas-negocio.md` — Dúvidas resolvidas/pendentes.