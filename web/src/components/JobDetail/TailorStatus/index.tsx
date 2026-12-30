import { Text } from '@/components/ui'
import type { TailorState } from '../TailorResults/types'
import { useTailorStatus } from './useTailorStatus'

export interface TailorStatusProps {
  state: TailorState
}

export function TailorStatus({ state }: TailorStatusProps) {
  const { text, tone } = useTailorStatus(state)

  return (
    <Text size="sm" tone={tone}>
      {text}
    </Text>
  )
}
