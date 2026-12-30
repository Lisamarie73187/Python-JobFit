import { Text } from '@/components/ui'
import type { TailorState } from '../TailorResults/types'

export interface TailorStatusProps {
  state: TailorState
}

export function TailorStatus({ state }: TailorStatusProps) {
  if (state.status === 'tailoring') {
    return (
      <Text size="sm" tone="muted">
        Tailoring and checking. This can take a minute.
      </Text>
    )
  }
  if (state.status === 'failed') {
    return (
      <Text size="sm" tone="danger">
        {state.message}
      </Text>
    )
  }
  return (
    <Text size="sm" tone="muted">
      Under 1¢ a run
    </Text>
  )
}
