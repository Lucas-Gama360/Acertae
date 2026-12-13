# Acertaê Frontend

Frontend do **Acertaê** - Sistema de gestão de viagens e prestação de contas para motoristas cegonheiros.

## Stack

- **Framework:** React 18+
- **Linguagem:** TypeScript
- **Build:** Vite 5+
- **Estilização:** Tailwind CSS 3+
- **PWA:** vite-plugin-pwa (Workbox)

## Pré-requisitos

- Node.js 18+
- npm 9+

## Setup

```bash
# Instalar dependências
npm install

# Iniciar servidor de desenvolvimento
npm run dev

# Build para produção
npm run build

# Preview do build
npm run preview

# Type checking
npm run typecheck

# Lint
npm run lint
```

## Estrutura do Projeto

```
frontend/
├── public/            # Assets estáticos (manifest, icons, robots)
├── src/
│   ├── app/           # Providers, roteamento, layout raiz
│   │   ├── providers.tsx
│   │   ├── router.tsx
│   │   └── layout.tsx
│   ├── features/      # Módulos por domínio (domain-driven)
│   │   ├── trips/
│   │   ├── fueling/
│   │   ├── expense/
│   │   ├── advance/
│   │   ├── attachment/
│   │   ├── report/
│   │   ├── auth/
│   │   └── settings/
│   ├── shared/        # Código compartilhado entre features
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── utils/
│   │   ├── types/
│   │   └── constants/
│   ├── services/      # Camada de infraestrutura
│   │   ├── api/
│   │   ├── storage/
│   │   ├── sync/
│   │   └── notifications/
│   ├── styles/
│   │   └── globals.css
│   ├── assets/
│   ├── main.tsx
│   └── App.tsx
├── index.html
├── vite.config.ts     # Vite + PWA config
├── tailwind.config.js
├── postcss.config.js
└── package.json
```

## PWA

O projeto está configurado como PWA usando `vite-plugin-pwa`:

- **Cache**: Service Worker gerado automaticamente com precache
- **Manifest**: Configurado para installability
- **Offline**: Base preparada para estratégias offline-first

Build de produção inclui:
- `dist/sw.js` - Service Worker
- `dist/manifest.webmanifest` - Manifest PWA
- `dist/registerSW.js` - Registro do Service Worker

## Desenvolvimento

### Mobile-first

O Acertaê é otimizado para dispositivos móveis (360px-420px). Considere isso ao desenvolver componentes.

### Dark Mode

Suporte a dark mode via Tailwind CSS class strategy:
- Configure `class="dark"` no elemento `<html>` para ativar
- Use `dark:` prefix nos componentes

## Scripts

| Comando | Descrição |
|---------|-----------|
| `npm run dev` | Inicia servidor de desenvolvimento (porta 5173) |
| `npm run build` | Build para produção (`dist/`), inclui type checking |
| `npm run preview` | Preview do build de produção |
| `npm run typecheck` | Apenas type checking (sem emit) |
| `npm run lint` | Lint com oxlint |

## Variáveis de Ambiente

```env
# Frontend (VITE_* expostos ao cliente)
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=Acertaê
```

Copie `.env.example` para `.env.local` e ajuste conforme necessário.

## Próximos Passos

1. Configurar React Router para navegação
2. Integrar TanStack Query para comunicação com API
3. Implementar autenticação (JWT)
4. Configurar IndexedDB (Dexie) para offline
5. Implementar features por domínio (trips, fueling, expense, etc.)

## Referências

- [Arquitetura do Projeto](../docs/04-arquitetura.md)
- [API Documentation](../docs/05-api.md)
- [Requisitos](../docs/02-requisitos.md)
