# 06 — Análise da Planilha Atual

> **Objetivo:** Documentar a estrutura e os cálculos identificados na planilha utilizada atualmente pelo motorista, servindo de base para as regras de negócio e validações.

---

## 1. Contexto

O motorista utiliza atualmente uma **planilha Excel pessoal** para controlar suas viagens. Esta planilha é a **fonte primária** das regras financeiras identificadas até o momento.

> **Importante:** A planilha **não foi compartilhada** neste momento. Esta documentação baseia-se nas informações relatadas verbalmente/escritas pelo motorista. O arquivo real deve ser obtido e analisado para confirmar/ajustar o que segue.

---

## 2. Estrutura Identificada

### 2.1 Colunas Principais

| Coluna | Tipo | Descrição Relatada |
|--------|------|-------------------|
| **Frete Total** | Valor (R$) | Valor bruto do frete acordado para a viagem |
| **Comissão** | Valor (R$) | 12% do Frete Total (calculado) |
| **Adiantamento** | Valor (R$) | 45% do Frete Total (calculado) |
| **Abastecimentos** | Valor (R$) | Soma dos abastecimentos registrados |
|| **C/D** | Texto/Código | **Significado: \"Carga/Descarga\"** — **não existe mais**. Significava taxa de carga/descarga na planilha antiga. Será contabilizado como **despesa** (categoria `documents` ou `other`) no novo sistema. |
| **Despesas** | Valor (R$) | Soma das outras despesas registradas |

### 2.2 Linhas / Registros

- Uma linha por **viagem**.
- Abastecimentos e despesas podem ser **detalhados em abas separadas** ou **linhas filhas** (a confirmar).
- Comprovantes: atualmente **não anexados na planilha** (guardados fisicamente ou em fotos no celular).

---

## 3. Cálculos Identificados

### 3.1 Valores Derivados (Fórmulas na Planilha)

```excel
Comissão     = Frete Total * 12%
Adiantamento = Frete Total * 45%
```

### 3.2 Total Considerado (Total de Gastos)

```
Total Considerado = Comissão + Abastecimentos + Despesas
```

> **Observação:** A **Comissão** entra no "Total Considerado" como se fosse um custo da viagem. **Confirmado:** O motorista recebe o **frete líquido** (já descontada a comissão da transportadora), mas deve prestar contas sobre o **valor bruto**. A comissão é calculada sobre o bruto e entra no total considerado.

### 3.3 Saldo Final

```
Saldo = Adiantamento - Total Considerado
```

- **Saldo Positivo** → Motorista tem a receber (diferença a seu favor).
- **Saldo Negativo** → Motorista deve devolver (ou será descontado no próximo frete).
- **Saldo Zero** → Contas fechadas.

---

## 4. Exemplo Numérico (Hipotético)

| Item | Valor (R$) | Fórmula |
|------|------------|---------|
| Frete Total | 2.500,00 | (informado) |
| Comissão (12%) | 300,00 | = 2500 * 0,12 |
| Adiantamento (45%) | 1.125,00 | = 2500 * 0,45 |
| Abastecimentos | 850,00 | (soma registrada) |
| Despesas | 180,00 | (soma registrada) |
| **Total Considerado** | **1.330,00** | = 300 + 850 + 180 |
| **Saldo** | **-205,00** | = 1.125 - 1.330 |

> Neste exemplo, o motorista **deve R$ 205,00** (saldo negativo).

---

## 5. Pontos de Atenção / Divergências Potenciais

| Item | O que a Planilha Mostra | Dúvida / Risco |
|------|------------------------|----------------|
| **% Comissão** | 12% fixo | **RESOLVIDO:** Percentual configurável pelo usuário (default 12%), pode variar por viagem (snapshot). |
| **% Adiantamento** | 45% fixo | **RESOLVIDO:** Percentual configurável pelo usuário (default 45%), pode variar por viagem (snapshot). Um único adiantamento por viagem, obrigatório. |
| **Comissão no Total Considerado** | Sim | **RESOLVIDO:** Correto. Motorista recebe líquido, presta contas do bruto. |
| **C/D** | Coluna presente | **RESOLVIDO:** Significava "Carga/Descarga". **Não existe mais** no novo sistema — vira despesa categoria `documents`. |
| **Adiantamento por viagem** | Não claro | **RESOLVIDO:** Exatamente um adiantamento por viagem, obrigatório (1:1). |
| **Abastecimentos/Despesas detalhados** | Não claro | **RESOLVIDO:** Sistema terá granularidade total (cada abastecimento/despesa individual). |
| **Arredondamento** | Não claro | **RESOLVIDO:** **Regra comercial** (>= 0.005 arredonda para cima). |
| **Viagens com múltiplos fretes** | Não suportado | **RESOLVIDO:** **1 só frete** por viagem, mas **múltiplos destinos** para entrega de veículos (ex: 4 cidades com 1 frete de 50.000). |
| **Troca de veículo no meio da viagem** | Não suportado | **RESOLVIDO:** Não necessário no MVP. Veículos não modelados. |

---

## 6. Necessidades de Análise Direta da Planilha

Para validar e refinar as regras, precisamos acessar a planilha real e verificar:

1. **Estrutura física**: Abas, nomes de colunas exatos, formatação condicional, validações de dados.
2. **Fórmulas reais**: Verificar se as fórmulas acima batem com o que está nas células.
3. **Exemplos reais**: Pelo menos 3-5 viagens completas com dados preenchidos.
4. **Abas auxiliares**: Cadastro de veículos, postos, categorias de despesa, etc.
5. **Macros/VBA**: Alguma automação?
6. **Histórico**: Quantas viagens? Há dados de anos anteriores?
7. **Comprovantes**: Como o motorista organiza hoje? (Pasta física, fotos no WhatsApp, Google Drive, etc.)

---

## 7. Mapeamento para o Sistema

| Planilha | Sistema (Proposta) | Status |
|----------|-------------------|--------|
| Linha de viagem | Entidade `Trip` | Mapeado |
| Frete Total | `Trip.freight_total` | Mapeado |
| Comissão (12%) | `Trip.commission_pct` (snapshot) + cálculo | Mapeado |
| Adiantamento (45%) | `Trip.advance_pct` (snapshot) + `Advance` records | Mapeado |
| Abastecimentos (soma) | `Fueling` records (detalhados) | **Melhoria: granularidade** |
| Despesas (soma) | `Expense` records (categorizados) | **Melhoria: granularidade** |
| C/D | **Resolvido: Carga/Descarga → despesa `documents`** | Não migra como coluna; vira categoria de despesa |
| Saldo | `TripFinancialSummary.balance` (calculado backend) | Mapeado |
| Comprovantes (fora da planilha) | `Attachment` (integrado) | **Melhoria: centralização** |

---

## 8. Próximos Passos

1. **Confirmar FN-07** (regra de arredondamento) com o motorista — único bloqueador financeiro restante.
2. **Validar RP-05** (layout padrão de relatório da transportadora) — se houver modelo obrigatório, ajustar template.
3. **Obter a planilha real** (arquivo .xlsx) do motorista para análise histórica e migração de dados.
4. **Analisar estrutura, fórmulas, abas, exemplos** da planilha real.
5. **Consolidar regras finais** no `01-regras-de-negocio.md` (já majoritariamente feito).
6. **Iniciar Fase 1 (backend)** após aprovação formal das regras financeiras.

---

## 9. Referências Cruzadas

- `01-regras-de-negocio.md` — Regras derivadas desta análise (precisam validação).
- `02-requisitos.md` — Requisitos funcionais baseados nestes cálculos.
- `03-modelagem-banco.md` — Campos das entidades originados aqui.
- `05-api.md` — Endpoints e response shapes (ex: `financial_summary`).
- `08-duvidas-negocio.md` — Dúvidas consolidadas para validar com motorista.