# 09 — Padrão de Commits

> **Status:** Definido  
> **Aplicável a:** Todo o repositório (frontend, backend, docs, infra)

---

## Contexto

O sistema precisa seguir um padrão rígido de commit para facilitar rastreabilidade e revisão de código.

---

## Decisão

### Tipos de Commit

| Tipo       | Descrição                              | Exemplo de Uso                          |
|------------|----------------------------------------|------------------------------------------|
| `chore`    | Estrutura, configs, dependências       | `chore(config): add eslint prettier`     |
| `feat`     | Nova funcionalidade                    | `feat(trip): add start/end trip actions` |
| `fix`      | Correção de bug                        | `fix(fueling): correct amount rounding`  |
| `refactor` | Refatoração sem mudança de comportamento | `refactor(expense): simplify category logic` |
| `docs`     | Apenas documentação                    | `docs(api): update attachment contracts` |
| `test`     | Testes (unit, integration, e2e)        | `test(trip): add financial summary tests` |

### Regras de Mensagem

- **Idioma:** Inglês
- **Casing:** Minúsculas (exceto siglas e nomes próprios: `API`, `SQL`, `PWA`, `LGPD`)
- **Generalizada:** Descrever *o que* mudou, não *como* (ex: `add` não `added`, `fix` não `fixed`)
- **Escopo obrigatório:** Identifica a área afetada (`trip`, `fueling`, `expense`, `auth`, `config`, `docs`, etc.)

### Formato

```
tipo(escopo): mensagem curta imperativa
```

**Exemplos:**

```
feat(trip): add multiple destinations support
fix(fueling): use commercial rounding for amounts
docs(api): update attachment mime types
refactor(auth): extract token refresh logic
test(expense): add category validation tests
chore(deps): upgrade fastapi to 0.115
```

### Fluxo de Commit

```bash
# 1. Stage changes
git add .

# 2. Commit with message
git commit -m "feat(trip): add multiple destinations support"

# 3. Push
git push
```

---

## Consequências

### Positivas
- Padrão de versionamento consistente
- Facilidade na localização e identificação de alterações
- Diffs de review limpos, sem ruído de formatação automática
- Automação futura de changelog (ex: `conventional-changelog`)

### Negativas / Riscos
- Curva de aprendizado inicial para o time
- Requer disciplina (lint com `commitlint` recomendado)

---

## Referências

- [Conventional Commits](https://www.conventionalcommits.org/)
- [commitlint](https://commitlint.js.org/)