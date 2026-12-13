import './index.css'

import { useState, useEffect } from 'react'

function App() {
  const [isPWAInstallable, setIsPWAInstallable] = useState(false)

  useEffect(() => {
    const handleBeforeInstall = (e: Event) => {
      e.preventDefault()
      setIsPWAInstallable(true)
    }

    const handleAppInstalled = () => {
      setIsPWAInstallable(true)
    }

    window.addEventListener('beforeinstallprompt', handleBeforeInstall)
    window.addEventListener('appinstalled', handleAppInstalled)

    return () => {
      window.removeEventListener('beforeinstallprompt', handleBeforeInstall)
      window.removeEventListener('appinstalled', handleAppInstalled)
    }
  }, [])

  return (
    <main className="min-h-screen flex flex-col items-center justify-center p-4">
      <div className="text-center">
        <h1 className="text-4xl md:text-5xl font-bold tracking-tighter mb-6">
          Acertaê
        </h1>
        <p className="text-lg opacity-70 mb-12 max-w-2xl">
          Sistema de gestão de viagens e prestação de contas para motoristas cegonheiros
        </p>

        <div className="grid gap-4 md:grid-cols-3 max-w-md mx-auto">
          <div>
            <div className="rounded-xl bg-muted p-6 flex items-center justify-center">
              <div className="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center">
                <svg className="w-6 h-6 text-primary" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5" />
                </svg>
              </div>
            </div>
            <p className="text-sm opacity-70 mt-2">Viagens</p>
          </div>
          <div>
            <div className="rounded-xl bg-muted p-6 flex items-center justify-center">
              <div className="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center">
                <svg className="w-6 h-6 text-primary" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M2 3h6l18 18-2.3 2.3L20.7 18H7l1.6-1.6L3.7 3H2z" />
                </svg>
              </div>
            </div>
            <p className="text-sm opacity-70 mt-2">Abastecimentos</p>
          </div>
          <div>
            <div className="rounded-xl bg-muted p-6 flex items-center justify-center">
              <div className="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center">
                <svg className="w-6 h-6 text-primary" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M7 22l10-5-10-5M7 12l-6 6v5h2v-5L7 12zm0-3l-6 6v5h2v-5L7 9z" />
                </svg>
              </div>
            </div>
            <p className="text-sm opacity-70 mt-2">Despesas</p>
          </div>
        </div>

        <div className="mt-12 pt-8 border-t max-w-xl w-full mx-auto">
          <p className="text-sm opacity-70 mb-4">
            Status: <span className="font-medium">Desenvolvimento inicial</span>
          </p>
          <p className="text-xs opacity-50">
            PWA: {isPWAInstallable ? 'Instalável' : 'Build configurada'} - vite-plugin-pwa configurado
          </p>
        </div>
      </div>
    </main>
  )
}

export default App