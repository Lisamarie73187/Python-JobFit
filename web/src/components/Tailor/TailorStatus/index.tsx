import { Text } from '@/components/ui'
import type { TailorState } from '../types'

export interface TailorStatusProps {
  state: TailorState
}

export function TailorStatus({ state }: TailorStatusProps) {
  if (state.status === 'tailoring') {
    return <Text tone="muted">Tailoring and checking your bullets. This can take a minute.</Text>
  }
  if (state.status === 'failed') return <Text tone="danger">{state.message}</Text>
  return null
}
