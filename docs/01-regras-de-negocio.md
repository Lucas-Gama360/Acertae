# 01 — Regras de Negócio do Acertaê

> **Status:** Regras consolidadas após validação. Itens marcados como **CONFIRMADO** estão definidos; itens com **PENDENTE** aguardam decisão futura.
>
> **Escopo:** Este documento cobre a **Fase 1 — MVP SaaS** (motoristas individuais, assinatura mensal). Regras específicas da Fase 2 (empresas) e Fase 3 (IA) estão documentadas em seções próprias ao final, mas **não implementadas no MVP**.

---

## 0. Modelo de Assinatura (SaaS — Fase 1)

O Acertaê é um SaaS. Cada motorista paga uma assinatura mensal para usar a plataforma.

### 0.1 Planos

| Plano | Preço | Limites | Observação |
|-------|-------|---------|------------|
| **Básico** | R$ 25,00/mês | Viagens ilimitadas, relatórios Excel/PDF, anexos | Plano padrão |
| **Premium** | R$ 30,00/mês | Tudo do Básico + leitura automatizada de nota fiscal e extração de dados | Recomendado para motoristas com alto volume |

### 0.2 Cobrança e Status

- `Subscription.status`: `incomplete`, `active`, `past_due`, `canceled`. (Não há `trialing` — sem trial gratuito.)
- Motorista com `status != 'active'`: pode ler e exportar dados próprios (LGPD), mas **não pode criar/editar** viagens, abastecimentos, despesas ou adiantamentos.
- `mercadopago_customer_id`: ID do cliente no Mercado Pago (provedor de pagamento único).
- `current_period_start` / `current_period_end`: vigência do período corrente.
- `cancel_at_end_of_period`: se o cancelamento entra em vigor no fim do período ou imediatamente.

### 0.3 Comportamento ao Vencer

- Ao vencer o período pago: bloqueio imediato de criação/edição de novos registros. Leitura dos dados mantida.
- 7 dias de inadimplência: status muda para `past_due`.
- 30 dias de inadimplência: status muda para `canceled`.
- Usuário com `canceled` pode ler/exportar dados, mas não criar/editar.

### 0.4 Cancelamento

- Motorista pode cancelar a assinatura a qualquer momento.
- Cancelamento imediato: acesso bloqueado ao criar/editar novos registros.
- Cancelamento ao fim do período: acesso mantido até `current_period_end`.
- Reativação: possível a qualquer tempo (volta para `active`).

### 0.5 Cobrança Anual

- Desconto de 20% para cobrança anual (Básico: ~R$ 255,00/ano; Premium: ~R$ 306,00/ano).
- Cobrança mensal permanece disponível como opção padrão.

---

## 1. Conceitos Fundamentais

| Conceito | Definição |
|----------|-----------|
| **Frete Total (Bruto)** | Valor total acordado para a viagem, **antes** de qualquer desconto. O motorista recebe o **líquido** (já descontada a comissão da transportadora), mas deve prestar contas sobre o **bruto**. |
| **Comissão** | Percentual da transportadora sobre o frete bruto. **Padrão: 12%**, mas configurável pelo usuário e **pode variar por viagem** (snapshot na viagem). |
| **Adiantamento** | Valor(es) recebido(s) antes/durante a viagem. **Padrão: 45% do frete bruto**, mas configurável. **Permitidos múltiplos adiantamentos por viagem** (não obrigatório registrar mais de um). |
| **Abastecimento** | Registro de compra de combustível. **Campos obrigatórios: valor, tipo de combustível**. Litros, km, posto, data/hora **não obrigatórios** — data/hora preenchidas automaticamente no momento do registro. |
| **Despesa** | Outros gastos da viagem. **Campos obrigatórios: categoria, valor**. Descrição **não obrigatória**. Cidade **não obrigatória**. |
| **C/D (Carga/Descarga)** | **Não existe mais**. Significava "carga e descarga" na planilha antiga. Será contabilizado como **despesa** (categoria `documents` ou `other`). |
| **Saldo** | `Saldo = Total de Adiantamentos - (Comissão + Total Abastecimentos + Total Despesas)`. O sistema **apenas informa se o saldo é negativo, neutro ou positivo**. O motorista trata o acerto com o patrão. |
| **Comprovantes** | **Opcionais no MVP**. Podem ser anexados a abastecimentos, despesas, adiantamentos ou à viagem. |

---

## 2. Regras Financeiras — Cálculos

### 2.1 Comissão

```
commission_value = freight_total * commission_pct / 100
```

- `commission_pct` é **snapshot** no momento da criação da viagem (não muda se o padrão do usuário mudar depois).
- Percentual padrão do usuário: `User.default_commission_pct` (default 12.00).
- Pode ser alterado pelo usuário a qualquer momento para viagens futuras.

### 2.2 Adiantamento Sugerido

```
suggested_advance = freight_total * advance_pct / 100
```

- `advance_pct` é **snapshot** na viagem.
- Percentual padrão do usuário: `User.default_advance_pct` (default 45.00).
- **Múltiplos adiantamentos permitidos**: o motorista registra cada recebimento (`Advance` records). A soma compõe `total_advances`.

### 2.3 Total Considerado (Custos da Viagem)

```
total_considered = commission_value + total_fuelings + total_expenses
```

- **Comissão entra no total considerado** (confirmado). A prestação de contas é sobre o valor bruto.

### 2.4 Saldo Final

```
balance = total_advances - total_considered
```

- **Positivo**: Motorista tem a receber.
- **Zero**: Contas fechadas.
- **Negativo**: Motorista deve devolver (ou será descontado no próximo frete).
- O sistema **não gerencia o acerto** (pagamento/devolução), apenas informa o status.

### 2.5 Precisão e Arredondamento

- Moeda: **BRL** com 2 casas decimais (`DECIMAL(12,2)`).
- Arredondamento: **Comercial** (>= 0.005 arredonda para cima) — **CONFIRMADO**.
- Percentuais: 2 casas decimais (`DECIMAL(5,2)`).

---

## 3. Regras Operacionais — Viagens

### 3.1 Status da Viagem (Machine de Estados)

```
planned → in_progress → finished → settled
                    ↘ cancelled
```

- **planned**: Viagem criada, ainda não iniciada. Editável.
- **in_progress**: Iniciada (`POST /trips/{id}/start`). Registra `actual_start_at` (data apenas no MVP; hora e km futuramente). Permite lançar abastecimentos, despesas, adiantamentos, anexos.
- **finished**: Finalizada (`POST /trips/{id}/finish`). Registra `actual_end_at` (data apenas no MVP; hora e km futuramente). Não permite novos lançamentos.
- **settled**: Prestação de contas concluída/entregue (status opcional, para controle do motorista).
- **cancelled**: Cancelada a qualquer momento antes de `finished`. Soft delete.

### 3.2 Dados da Viagem (MVP)

| Campo | Obrigatório? | Observação |
|-------|--------------|------------|
| Origem | Sim | Texto livre (cidade/estado) |
| **Destinos (lista)** | Sim | **Múltiplos destinos permitidos** (ex: entrega em 4 cidades). O primeiro é o destino principal; demais são paradas de entrega. Texto livre (cidade/estado). |
| Frete Total (Bruto) | Sim | Decimal |
| % Comissão | Sim | Snapshot do padrão do usuário (editável na criação) |
| % Adiantamento | Sim | Snapshot do padrão do usuário (editável na criação) |
| Data Início Prevista | Não | Opcional |
| Data Início Real | Sim (ao iniciar) | Preenchida automaticamente no `start` |
| Data Fim Real | Sim (ao finalizar) | Preenchida automaticamente no `finish` |
| Km Inicial / Final | **Não no MVP** | Futuro: hodômetro |
| Cavalo / Carreta | **Não no MVP** | Não influencia no acerto; entidades removidas |
| Observações | Não | Texto livre, breve detalhamento da viagem |

### 3.3 Veículos (Cavalo/Carreta)

> **DECISÃO CONFIRMADA:** Informações de veículo (placa, marca, modelo, ano, renavam) **não são necessárias no MVP**. Não influenciam no acerto financeiro. As entidades `VehicleTractor` e `VehicleTrailer` **não serão criadas no MVP**. Podem ser adicionadas futuramente (Fase 2) se houver necessidade de gestão de frota.

---

## 4. Regras — Abastecimentos

| Campo | Obrigatório? | Observação |
|-------|--------------|------------|
| Valor (R$) | **Sim** | Decimal |
| Tipo de Combustível | **Sim** | `diesel_comum`, `diesel_s10`, `diesel_aditivado`, `outro` |
| Litros | **Não** | Opcional |
| Km (hodômetro) | **Não** | Opcional |
| Posto | **Não** | Opcional |
| Cidade do Posto | **Não** | Opcional |
| Data/Hora | **Automática** | Preenchida no momento do registro (client-side) |
| Comprovante | **Não** | Opcional no MVP |
| Observações | Não | Texto livre |

> **Regra:** Abastecimentos só podem ser lançados em viagens com status `in_progress`.

---

## 5. Regras — Despesas

### 5.1 Categorias (Enum Confirmado)

| Código | Label | Exemplos | Regra de Cobertura |
|--------|-------|----------|-------------------|
| `toll` | Pedágio | Praças de pedágio | Empresa cobre (lança como despesa) |
| `meal` | Refeição | Almoço, jantar, lanche | **Por conta do motorista** (lança para controle próprio) |
| `lodging` | Hospedagem | Hotel, pousada | **Empresa cobre** (sem limite, lança como despesa) |
| `maintenance` | Manutenção/Lavagem | Lavagem, troca de óleo, reparo emergencial | **Empresa cobre** (lança como despesa) |
| `documents` | Documentos/Taxas | Pesagem, emissão de documentos, **carga/descarga (ex-C/D)** | Empresa cobre |
| `other` | Outros | Qualquer outro gasto | Conforme acordado |

### 5.2 Campos

| Campo | Obrigatório? | Observação |
|-------|--------------|------------|
| Categoria | **Sim** | Enum acima |
| Valor (R$) | **Sim** | Decimal |
| Descrição | **Não** | Opcional |
| Data/Hora | **Automática** | Preenchida no momento do registro |
| Cidade | **Não** | Opcional |
| Comprovante | **Não** | Opcional no MVP |
| Observações | Não | Texto livre |

> **Regra:** Despesas só podem ser lançadas em viagens com status `in_progress`.

---

## 6. Regras — Adiantamentos

| Campo | Obrigatório? | Observação |
|-------|--------------|------------|
| Valor (R$) | **Sim** | Decimal |
| Descrição | Não | Ex: "Adiantamento inicial", "Complemento em Ribeirão Preto" |
| Data/Hora Recebimento | **Sim** | Informada pelo usuário (pode ser data passada) |
| Origem/Fonte | Não | `empresa`, `pessoal`, `outro` (enum sugerido) |
| Comprovante | **Não** | Opcional no MVP |

> **Regra:** Múltiplos adiantamentos permitidos por viagem. Não há mínimo nem máximo.

---

## 7. Regras — Anexos / Comprovantes

- **Opcionais no MVP** para todos os tipos (abastecimento, despesa, adiantamento, viagem).
- Tipos aceitos: `image/jpeg`, `image/png`, `image/heic`, `application/pdf` — **NF-e eletrônica ou foto/cupom fiscal (SAT/NFC-e)**.
- Tamanho máximo: **10 MB** (compressão client-side recomendada para < 1 MB).
- Upload via **Presigned URL** (S3/MinIO/local) — fluxo assíncrono.
- Polimórficos: `owner_type` + `owner_id` (advance, fueling, expense, trip).
- **Naming convention backend**: `trip_{tripId}_{type}_{seq}.{ext}` (ex: `trip_12_fueling_01.jpg`) — padronização automática.
- **Retenção**: **3 meses** de visualização garantida; arquivamento posterior conforme LGPD.
- Organização atual do motorista: **entrega física no acerto**; anexo no app é **controle pessoal** (galeria ou foto na hora).

---

## 8. Regras — Relatórios (Prestação de Contas)

### 8.1 Formatos

- **Excel (.xlsx)** — para conferência de fórmulas e dados.
- **PDF (.pdf)** — para entrega/impressão.

### 8.2 Conteúdo do Relatório

- Dados da viagem: origem, destino, datas, frete bruto, % comissão, % adiantamento.
- **Frota do motorista** (informada no cadastro do usuário) — **sem placas**.
- Detalhamento: comissão, adiantamentos (lista), abastecimentos (lista), despesas (lista por categoria).
- Total considerado e saldo final (negativo/neutro/positivo).
- Índice de anexos (lista com links para download) — **não embutir imagens no PDF**.
- Assinatura/validação: **não no MVP** (futuro: assinatura digital).

### 8.3 Geração

- **Síncrona no MVP** (rápido, poucas linhas).
- Futuro: assíncrona com job + polling/WebSocket se relatórios complexos.

### 8.4 Assinatura e Modelo

- **Assinatura digital/carimbo**: **Não no MVP**.
- **Modelo padrão da transportadora**: **Não existe** — template próprio do sistema.

---

## 9. Regras — Usuário / Motorista (Cadastro)

| Campo | Obrigatório? | Observação |
|-------|--------------|------------|
| Email | **Sim** | Login único |
| Senha | **Sim** | Hash bcrypt/argon2 |
| Nome Completo | **Sim** | |
| CPF | **Sim** | Formatado (000.000.000-00), criptografado em repouso |
| CNH | **Não** | **Não necessário no MVP** (removido) |
| Telefone/WhatsApp | Não | Opcional |
| % Comissão Padrão | Sim | Default 12.00, editável |
| % Adiantamento Padrão | Sim | Default 45.00, editável |
| Frota (lista de veículos) | Não | Texto livre / lista simples para constar no relatório |

> **LGPD:** Soft delete (`deleted_at`) em todas as entidades. Direito à exclusão/anonymização.

---

## 10. Resumo de Decisões Confirmadas (Checklist)

| # | Decisão | Status |
|---|---------|--------|
| 1 | Frete informado é **bruto**; motorista recebe líquido | ✅ CONFIRMADO |
| 2 | Comissão **entra no Total Considerado** | ✅ CONFIRMADO |
| 3 | % Comissão (12%) e % Adiantamento (45%) são **padrões configuráveis**, com snapshot na viagem | ✅ CONFIRMADO |
| 4 | **Múltiplos adiantamentos** permitidos por viagem | ✅ CONFIRMADO |
| 5 | C/D = **Carga/Descarga** → vira despesa categoria `documents` | ✅ CONFIRMADO |
| 6 | Viagem: apenas **data** de início/fim no MVP (hora/km futuramente) | ✅ CONFIRMADO |
| 7 | Abastecimento: **tipo combustível obrigatório**; litros, km, posto, data/hora **não obrigatórios** (data/hora auto) | ✅ CONFIRMADO |
| 8 | Despesa: **descrição não obrigatória**; cidade **não obrigatória** | ✅ CONFIRMADO |
| 9 | Comprovantes **opcionais no MVP** | ✅ CONFIRMADO |
| 10 | Saldo: sistema informa apenas **negativo/neutro/positivo** | ✅ CONFIRMADO |
| 11 | Relatório: **sem placas**; com **frota do motorista** (cadastro) | ✅ CONFIRMADO |
| 12 | **CNH não necessária** | ✅ CONFIRMADO |
| 13 | **Veículos (cavalo/carreta) não necessários no MVP** | ✅ CONFIRMADO |
| 14 | **Km no abastecimento não obrigatório** | ✅ CONFIRMADO |
| 15 | **Cidade da despesa não obrigatória** | ✅ CONFIRMADO |
| 16 | **Arredondamento: Comercial (>= 0.005 arredonda)** | ✅ CONFIRMADO |
| 17 | **Múltiplos destinos por viagem** (1 frete, várias entregas) | ✅ CONFIRMADO |
| 18 | **Refeição: conta do motorista**; **Hospedagem/Manutenção: empresa cobre** | ✅ CONFIRMADO |
| 19 | **Observações da viagem: opcional, breve** | ✅ CONFIRMADO |
| 20 | **Comprovantes: NF-e ou foto/cupom; naming automático; retenção 3 meses** | ✅ CONFIRMADO |
| 21 | **Assinatura digital: não**; **Modelo transportadora: não** | ✅ CONFIRMADO |
| 22 | **Offline-first obrigatório** (conexão intermitente) | ✅ CONFIRMADO |
| 23 | **PWA Android + iOS**; **Tema claro/escuro** | ✅ CONFIRMADO |
| 24 | **Assinatura mensal (SaaS)** obrigatória para uso da plataforma | ✅ CONFIRMADO |

---

## 11. Fase 2 — Empresas (Futuro — Não Implementar no MVP)

Regras que serão válidas quando a Fase 2 for aprovada:

- **Multi-tenancy:** `company_id` em todas as entidades principais (`User`, `Trip`, `Advance`, `Fueling`, `Expense`, `Attachment`, `Subscription`). Isolamento de dados por empresa.
- **Vinculação motorista-empresa:** Motorista se cadastra individualmente (`company_id = NULL`). Empresa convida via email/token → Motorista aceita → vinculação criada.
- **RBAC:** Papéis `driver`, `company_admin`, `super_admin`.
- **Painel administrativo:** Empresa visualiza viagens, gastos e relatórios de todos os motoristas vinculados.
- **Cobrança empresarial:** Planos diferentes para empresas (preço por motorista, plano empresarial).
- **Relatórios gerenciais:** Consolidados por empresa/período/motorista.

---

## 12. Fase 3 — IA (Futuro — Não Implementar no MVP)

Regras que serão válidas quando a Fase 3 for aprovada:

- **Estimativa de custos:** Com base em histórico de viagens do motorista, estimar combustível, pedágios e despesas para uma nova viagem.
- **Detecção de discrepâncias:** Alertar quando gasto real diverge significativamente do estimado.
- **Análise preditiva:** Sugerir melhorias de rota, horários e fornecedores com base em padrões históricos.

---

## 13. Referências Cruzadas

- `00-visao-geral.md` — Visão das três fases evolutivas.
- `02-requisitos.md` — Requisitos funcionais mapeados.
- `03-modelagem-banco.md` — Entidades refletindo estas regras (incluindo `Subscription`).
- `04-arquitetura.md` — Decisões técnicas que guiam implementação.
- `05-api.md` — Contratos de API baseados nestas regras.
- `06-planilha-atual.md` — Origem das regras.
- `07-roadmap.md` — Fases de implementação.
- `08-duvidas-negocio.md` — Dúvidas resolvidas e pendentes (assinatura, Fase 2, Fase 3).
- `09-fases-evolutivas.md` — Detalhamento das três fases e critérios de transição.
