# TypeScript — Referência Técnica (Acertaê)

## 1. O que é e função no Acertaê
Linguagem tipada do frontend, modo strict.

## 2. Instalação e configuração
- Configurado via `tsconfig.json` (strict).

## 3. Comandos mais utilizados
```bash
npx tsc --noEmit
```

## 4. Exemplos práticos
```ts
interface Trip {
  id: string;
  origin: string;
}
```

## 5. Conceitos importantes
- Interfaces, generics, union types.

## 6. Boas práticas
- Evitar `any`; usar tipos explícitos.

## 7. Erros comuns
- `Object is possibly null`: usar narrowing.

## 8. Documentação oficial
- https://www.typescriptlang.org/docs/