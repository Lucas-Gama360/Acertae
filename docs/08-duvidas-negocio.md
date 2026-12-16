# 08 — Dúvidas de Negócio (Para Validação)

> **Status:** Lista consolidada de tudo que **precisa ser confirmado** antes de implementar regras financeiras, modelagem definitiva e fluxos de tela.
> **Prioridade:** 🔴 **Bloqueador** | 🟡 **Importante** | 🟢 **Desejável**
> **Atualização:** Muitas dúvidas foram respondidas — itens resolvidos marcados como ✅ **RESOLVIDO**.

---

## 1. Regras Financeiras — Cálculos Principais

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **FN-01** | O **frete informado** é **bruto** (valor total antes da comissão) ou **líquido** (já descontada a comissão da transportadora)? | 🔴 | ✅ **RESOLVIDO** | **Frete LÍQUIDO** — motorista recebe o frete líquido e presta contas do valor bruto. Comissão é calculada sobre o bruto. |
| **FN-02** | A **comissão é sempre 12%**? Varia por empresa, tipo de carga, negociação? | 🔴 | ✅ **RESOLVIDO** | Percentual **configurável pelo usuário** (default 12%), pode variar com o tempo. Snapshot na viagem (`Trip.commission_pct`). |
| **FN-03** | O **adiantamento é sempre 45% do frete**? Existe adiantamento complementar durante a viagem? | 🟡 | ✅ **RESOLVIDO** | Percentual **configurável pelo usuário** (default 45%), pode variar. **Múltiplos adiantamentos permitidos** por viagem, não obrigatórios. |
| **FN-04** | **Total Considerado = Comissão + Abastecimentos + Despesas** está correto? Ou deveria ser `Abastecimentos + Despesas` apenas? | 🔴 | ✅ **RESOLVIDO** | **Total Considerado = Comissão + Abastecimentos + Despesas** (conforme planilha original). |
| **FN-05** | **Saldo = Adiantamentos - Total Considerado** está correto? Há outras deduções? | 🔴 | ✅ **RESOLVIDO** | **Saldo = Total Adiantamentos - (Comissão + Abastecimentos + Despesas)**. Sistema informa apenas se saldo é **negativo / neutro / positivo**. Motorista acerta com o patrão. |
| **FN-06** | Como tratar **saldo negativo**? Motorista devolve em dinheiro? Desconta do próximo frete? Gera "dívida"? | 🟡 | ✅ **RESOLVIDO** | Sistema **só informa** (negativo/neutro/positivo). Não gerencia cobrança/devolução. |
| **FN-07** | **Arredondamento**: Trabalha com centavos? Regra: bancário (parar no par) ou comercial (>=5 arredonda)? | 🟡 | ✅ **RESOLVIDO** | **Regra comercial** (>=5 arredonda). |
| **FN-08** | **Moeda**: Apenas BRL? Precisa suportar centavos em todos os campos? | 🟢 | ✅ **RESOLVIDO** | Apenas **BRL**, `DECIMAL(12,2)` em todos campos monetários. |

---

## 2. Estrutura da Viagem

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **TV-01** | A viagem tem **km inicial e km final** (hodômetro)? São obrigatórios? | 🟡 | ✅ **RESOLVIDO (PARCIAL)** | **MVP:** Apenas **data de início e término** (DATE). **Futuro:** adicionar hora e km inicial/final. |
| **TV-02** | Existe conceito de **viagem "iniciada" / "finalizada"** com data/hora automática ou manual? | 🟡 | ✅ **RESOLVIDO** | Sim: **Iniciar viagem** (status → `in_progress`, data início automática) e **Finalizar viagem** (status → `finished`, data fim automática). MVP: apenas **DATE** (sem hora). |
| **TV-03** | Uma viagem pode ter **múltiplos fretes** (carregamento fracionado, múltiplos destinos)? | 🟢 | ✅ **RESOLVIDO** | **1 só frete** por viagem, mas **múltiplos destinos** para entrega de veículos (ex: 4 cidades com 1 frete de 50.000). |
| **TV-04** | Pode haver **troca de cavalo ou carreta** no meio da viagem? | 🟢 | ✅ **RESOLVIDO** | **Não necessário no MVP**. Veículos não são modelados. |
| **TV-05** | Quais **dados do motorista** vão no relatório? (Nome, CPF, CNH, telefone, endereço?) | 🟡 | ✅ **RESOLVIDO** | **Nome, CPF, telefone**. **CNH não necessária**. **Frota do motorista** (informada no cadastro, opcional) deve constar no relatório. Sem placas. |
| **TV-06** | A viagem tem **observações/livres**? Campos estruturados (cliente, tipo de veículo transportado)? | 🟢 | ✅ **RESOLVIDO** | **Opcional** — breve detalhamento livre (`Trip.notes`). Não obrigatório. |

---

## 3. Abastecimentos

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **AB-01** | **Tipo de combustível** é relevante? (Diesel comum, S10, aditivado, outro) | 🟡 | ✅ **RESOLVIDO** | **Obrigatório**: `diesel_comum`, `diesel_s10`, `diesel_aditivado`, `outro`. |
| **AB-02** | **Litros** é campo obrigatório? Ou só valor? | 🟡 | ✅ **RESOLVIDO** | **Opcional**. Apenas `amount` e `fuel_type` são obrigatórios. |
| **AB-03** | **Quilometragem (hodômetro)** no momento do abastecimento é registrada? | 🟡 | ✅ **RESOLVIDO** | **Opcional**. |
| **AB-04** | O motorista abastece **sempre tanque cheio** ou às vezes parcial? | 🟢 | ✅ **RESOLVIDO** | **Não obrigatoriamente tanque cheio** — o motorista escolhe. MVP não valida isso. |
| **AB-05** | Comprovante: **Nota fiscal eletrônica (NF-e)** ou **cupom fiscal (SAT/NFC-e)**? Ambos? | 🟡 | ✅ **RESOLVIDO** | **NF-e ou foto/cupom fiscal (SAT/NFC-e)**. MVP: anexo opcional (foto/PDF). MIME: `image/*`, `application/pdf`. |

---

## 4. Despesas

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **DP-01** | Quais **categorias de despesa** o motorista usa hoje? | 🟡 | ✅ **RESOLVIDO** | `toll` (pedágio), `meal` (refeição), `lodging` (hospedagem), `maintenance` (manutenção), `documents` (documentos — **inclui antigo C/D**), `other`. |
| **DP-02** | **Pedágio**: Registra por praça ou soma do dia? Precisa tag automática? | 🟢 | ✅ **RESOLVIDO (MVP)** | MVP: **manual**, por lançamento. Futuro: integração tag (Sem Parar, ConectCar). |
| **DP-03** | **Refeição/Hospedagem**: Tem limite diário (diária) ou é livre? | 🟢 | ✅ **RESOLVIDO** | **Refeição = conta do motorista** (sem limite, lança para controle). **Hospedagem = empresa cobre** (sem limite diário, lança para prestação de contas). |
| **DP-04** | **Manutenção**: Lavagem, óleo, pneu, reparo — todas entram como despesa da viagem? | 🟡 | ✅ **RESOLVIDO** | **Sim, todas entram como despesa** (categoria `maintenance`). **Empresa cobre**. Futuro: separar custo fixo do veículo. |
| **DP-05** | Comprovante de despesa é **sempre exigido** ou só acima de certo valor? | 🟡 | ✅ **RESOLVIDO** | **Opcional** no MVP para todas as despesas. |

---

## 5. Adiantamentos

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **AD-01** | Adiantamentos podem vir de **fontes diferentes**? (Empresa, conta pessoal, adiantamento de frete anterior) | 🟡 | ✅ **RESOLVIDO** | Campo `Advance.source` (enum sugerido: `empresa`, `pessoal`, `outro`). |
| **AD-02** | Existe **comprovante de adiantamento** (recibo, print de PIX/TED)? | 🟡 | ✅ **RESOLVIDO** | **Opcional** no MVP. Anexo em `Advance` suportado. |
| **AD-03** | O **percentual 45%** é regra da transportadora ou combinado? Pode variar por viagem? | 🔴 | ✅ **RESOLVIDO** | **Configurável pelo usuário** (default 45%), pode variar. Snapshot na viagem (`Trip.advance_pct`). |
| **AD-04** | Adiantamento **complementar** (no meio da viagem) é comum? Como é solicitado? | 🟡 | ✅ **RESOLVIDO** | **Múltiplos adiantamentos permitidos** por viagem. UX: botão "Adicionar adiantamento" na viagem em andamento. |

---

## 6. Anexos / Comprovantes

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **AX-01** | Como o motorista **organiza comprovantes hoje**? | 🟡 | ✅ **RESOLVIDO** | Entrega direto no acerto com o chefe. Anexo no app = controle próprio. UX: **câmera na hora** ou **galeria** (ambos). |
| **AX-02** | **Todos** os comprovantes são guardados? Ou só acima de valor X? | 🟢 | ✅ **RESOLVIDO** | **Opcional** para todos os tipos (abastecimento, despesa, adiantamento, viagem). |
| **AX-03** | Precisa **renomear/organizar** arquivos? | 🟢 | ✅ **RESOLVIDO** | **Backend padroniza**: `trip_{tripId}_{type}_{seq}.{ext}` (auto). Frontend não renomeia. |
| **AX-04** | **Tempo de guarda**: Quanto tempo os comprovantes devem ficar disponíveis? | 🟢 | ✅ **RESOLVIDO** | **3 meses** visualização garantida; arquivamento posterior conforme LGPD. |

---

## 7. Coluna "C/D" da Planilha — **RESOLVIDA**

| # | Dúvida | Prioridade | Status | Resolução |
|---|--------|------------|--------|-----------|
| **CD-01** | O que significa "C/D"? | 🔴 | ✅ **RESOLVIDO** | Significava **Carga/Descarga** na planilha de acertos. **Não existe mais** — será contabilizado como **despesa** (categoria `documents`). |
| **CD-02** | Quais valores possíveis aparecem nessa coluna? | 🔴 | ✅ **RESOLVIDO** | Coluna **removida**. Não migra para o sistema. |
| **CD-03** | Essa coluna afeta algum cálculo ou é só informativa? | 🔴 | ✅ **RESOLVIDO** | Era informativa na planilha. No sistema: vira despesa categoria `documents`. |

---

## 8. Relatórios / Prestação de Contas

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **RP-01** | Para **quem** o relatório é entregue? | 🟡 | ✅ **RESOLVIDO** | **Motorista entrega para o patrão** (transportadora/empresa). |
| **RP-02** | O relatório precisa de **assinatura digital** ou **carimbo**? | 🟢 | ✅ **RESOLVIDO** | **Não** — MVP: PDF simples sem assinatura. |
| **RP-03** | Formato preferido: **Excel** (conferir fórmulas) ou **PDF** (entregar/imprimir)? Ambos? | 🟡 | ✅ **RESOLVIDO** | **Ambos** — Excel e PDF. |
| **RP-04** | O relatório deve incluir **fotos dos comprovantes** embedded ou só **índice** com links? | 🟢 | ✅ **RESOLVIDO** | **Índice de anexos** no relatório (links para download). Não embedar imagens no PDF. |
| **RP-05** | Existe **modelo padrão** da transportadora que o motorista deve seguir? | 🔴 | ✅ **RESOLVIDO** | **Não** — MVP: template próprio padrão. |

---

## 9. Fluxo Operacional / UX

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **UX-01** | O motorista tem **conexão de internet confiável** durante a viagem? | 🟡 | ✅ **RESOLVIDO** | **Intermitente** — offline-first obrigatório. **IndexedDB + Service Worker + Background Sync** para fila de mutações. |
| **UX-02** | Qual **modelo de celular** usa? Android versão? iOS versão? | 🟢 | ✅ **RESOLVIDO** | **Android + iOS** via **PWA única base**. iOS nativo futuro se necessário. |
| **UX-03** | Prefere **tema claro ou escuro**? Usa à noite/luz solar forte? | 🟢 | ✅ **RESOLVIDO** | **Ambos** — Tailwind `dark:` mode (class strategy). |
| **UX-04** | Como **navega entre telas** hoje? | 🟢 | ✅ **RESOLVIDO** | Wireframes/Figma futuros. MVP: navegação padrão bottom-tab + stack. |
| **UX-05** | Há **outras pessoas** que acessam a planilha? | 🟡 | ✅ **RESOLVIDO** | **Não** — MVP single-user. Futuro: multi-tenant (Fase 2). |

---

## 10. Modelo de Negócio — Assinatura (Fase 1 SaaS) — **✅ RESOLVIDO**

| # | Dúvida | Prioridade | Status | Resolução / Contexto |
|---|--------|------------|--------|---------------------|
| **SB-01** | Qual o **preço da assinatura mensal**? | 🔴 | ✅ **RESOLVIDO** | Plano Básico: R$ 25,00/mês. Plano Premium: R$ 30,00/mês. |
| **SB-02** | Quais **planos** existem? | 🔴 | ✅ **RESOLVIDO** | **Básico:** Viagens ilimitadas, relatórios Excel/PDF, anexos. **Premium:** Tudo do Básico + leitura automatizada de nota fiscal e extração de dados, retirando a necessidade de lançar abastecimentos, despesas e afins de forma manual. |
| **SB-03** | Existe **trial gratuito**? | 🟡 | ✅ **RESOLVIDO** | **Não.** Não haverá trial gratuito. O usuário paga desde o primeiro dia de uso. |
| **SB-04** | Qual **provedor de pagamento**? | 🔴 | ✅ **RESOLVIDO** | **Mercado Pago** (prioridade para Brasil, aceita PIX, boleto e cartão, SDK maduro). Usa `mercadopago_customer_id`. |
| **SB-05** | O que acontece quando a assinatura **vence**? | 🟡 | ✅ **RESOLVIDO** | Bloqueia a criação/edição de novos registros imediatamente ao vencer, mas mantém a leitura dos dados até o fim do período pago. Após 7 dias de inadimplência, status → `past_due`. Após 30 dias, status → `canceled`. |
| **SB-06** | Usuário com assinatura cancelada pode **ler** seus dados? | 🟢 | ✅ **RESOLVIDO** | **Sim.** Pode ler e exportar seus próprios dados (conformidade com LGPD), mas não pode criar ou editar novos registros. |
| **SB-07** | Existe **desconto anual**? | 🟢 | ✅ **RESOLVIDO** | **Sim.** Desconto de 20% para cobrança anual (Básico: ~R$ 255,00/ano; Premium: ~R$ 306,00/ano). |

---

## 11. Fase 2 — Empresas (Futuro) — **PENDENTE**

| # | Dúvida | Prioridade | Status | Contexto / Impacto |
|---|--------|------------|--------|-------------------|
| **E2-01** | Como as **empresas se cadastram**? (Auto-cadastro ou convite da plataforma?) | 🟡 | 🔵 **FASE 2** | Define o fluxo de onboarding da tabela `Company` |
| **E2-02** | Como as **empresas contratam motoristas**? (Convite por email/token?) | 🟡 | 🔵 **FASE 2** | Define o fluxo da tabela `CompanyMember` |
| **E2-03** | Como os **motoristas são vinculados** a empresas? (Aceite de convite, código, link?) | 🟡 | 🔵 **FASE 2** | Define o estado `status` de `CompanyMember` (`invited`, `active`) |
| **E2-04** | Existem **preços diferentes para empresas**? (Plano empresarial por motorista?) | 🟡 | 🔵 **FASE 2** | Define se `Subscription` precisa de preço por empresa |
| **E2-05** | Quem **paga a assinatura**? (O motorista individual ou a empresa por motorista?) | 🔴 | 🔵 **FASE 2** | Impacta o modelo de cobrança da Fase 2 |
| **E2-06** | Empresa pode **ver todos os dados** dos motoristas vinculados? Ou apenas resumo financeiro? | 🟡 | 🔵 **FASE 2** | Define escopo do painel administrativo e RBAC |

---

## 12. Fase 3 — IA (Futuro) — **PENDENTE**

| # | Dúvida | Prioridade | Status | Contexto / Impacto |
|---|--------|------------|--------|-------------------|
| **IA-01** | Quais **dados históricos** são suficientes para estimativa de custos? | 🟢 | 🔵 **FASE 3** | Define volume mínimo de viagens para predição |
| **IA-02** | Qual **margem de erro** é aceitável na estimativa de custos? | 🟢 | 🔵 **FASE 3** | Define precisão do modelo de IA |
| **IA-03** | O motorista quer **alertas automáticos** de discrepância? Ou apenas consulta? | 🟢 | 🔵 **FASE 3** | Define se `discrepancy_flag` gera notificação ativa |

---

## 13. Integrações Futuras (Visão de Longo Prazo — Fase 2/3)

| # | Dúvida | Prioridade | Status | Contexto / Impacto |
|---|--------|------------|--------|-------------------|
| **IF-01** | A transportadora **fornece API/portal** com fretes, adiantamentos, status? | 🟢 | 🔵 **FASE 2** | Futuro: import automático. MVP: manual. |
| **IF-02** | O motorista usa **tag de pedágio** (Sem Parar, ConectCar, Veloe)? Quer importar? | 🟢 | 🔵 **FASE 2** | Futuro: API tags. |
| **IF-03** | Usa **app de gestão de frota** (Cobli, OnMaps, TruckPad, etc.)? | 🟢 | 🔵 **FASE 2** | Possível integração ou migração. |
| **IF-04** | Tem **contador/escritório** que recebe a prestação de contas? Formato que pedem? | 🟢 | 🔵 **FASE 2** | Layout do relatório gerencial. |
| **IF-05** | **Roteirização**: Precisa estimar rota, distância, pedágios, consumo de combustível? | 🟢 | 🔵 **FASE 2** | Integração OSRM/Google Maps, APIs de pedágio. |
| **IF-06** | **OCR**: Digitalização inteligente de notas fiscais, recibos, comprovantes? | 🟢 | 🔵 **FASE 2** | AWS Textract / Google Vision → preenchimento automático. |

---

## 14. Resumo de Bloqueadores Restantes (Must-Resolve Antes de Codificar)

| Código | Descrição | Onde Impacta |
|--------|-----------|--------------|
| **FN-07** | Regra de arredondamento (bancário vs comercial) | Cálculos financeiros, precisão decimal |
| **RP-05** | Modelo padrão de relatório da transportadora (layout obrigatório?) | Layout Excel/PDF |
| **UX-01** | Conectividade do motorista na estrada | Prioridade offline-first, estratégia de sync |
| **SB-01** a **SB-07** | Modelo de negócio da assinatura (preço, planos, trial, provedor) | Tabela `Subscription`, regras de cobrança |
| **E2-01** a **E2-06** | Fase 2 — Empresas (cadastro, vínculo, preços, pagamento) | Multi-tenancy, `company_id`, RBAC |

> **Itens resolvidos nesta revisão:** FN-01 a FN-08, TV-01, TV-02, TV-04, TV-05, AB-01 a AB-03, DP-01, DP-02, DP-05, AD-01 a AD-04, CD-01 a CD-03, RP-01, RP-03, RP-04, UX-01 a UX-05.

---

## 15. Próximos Passos

1. **Confirmar SB-01 a SB-07** (modelo de assinatura) com o produto/negócio.
2. **Confirmar FN-07** (arredondamento) e **RP-05** (layout relatório) com o motorista.
3. **Validar UX-01** (conectividade) para definir escopo do offline-first no MVP.
4. **Preencher este documento** com as respostas → mover itens resolvidos para `01-regras-de-negocio.md` como **CONFIRMADO**.
5. **Atualizar modelagem, API, requisitos** baseados nas respostas.
6. **Aprovação formal** das regras financeiras e de assinatura antes de iniciar Fase 1 (backend).

---

## 16. Referências Cruzadas

- `01-regras-de-negocio.md` — Regras atuais (precisam validação).
- `02-requisitos.md` — Requisitos que dependem destas respostas.
- `03-modelagem-banco.md` — Campos/enums que mudam conforme respostas (incluindo `Subscription`).
- `04-arquitetura.md` — Decisões técnicas que guiam implementação.
- `05-api.md` — Contratos que dependem de regras confirmadas.
- `06-planilha-atual.md` — Origem da maioria destas dúvidas.
- `07-roadmap.md` — Bloqueadores que atrasam fases.
- `09-fases-evolutivas.md` — Detalhamento das três fases e critérios de transição.
