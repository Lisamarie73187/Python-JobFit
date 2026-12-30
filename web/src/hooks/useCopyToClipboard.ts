import { useEffect, useState } from 'react'

export type CopyStatus = 'idle' | 'copied' | 'failed'

const RESET_AFTER_MS = 2000

interface UseCopyToClipboardResult {
  status: CopyStatus
  copy: () => void
}

export function useCopyToClipboard(text: string): UseCopyToClipboardResult {
  const [status, setStatus] = useState<CopyStatus>('idle')

  useEffect(() => {
    if (status === 'idle') return
    const timer = window.setTimeout(() => setStatus('idle'), RESET_AFTER_MS)
    return () => window.clearTimeout(timer)
  }, [status])

  function copy(): void {
    navigator.clipboard.writeText(text).then(
      () => setStatus('copied'),
      () => setStatus('failed'),
    )
  }

  return { status, copy }
}
