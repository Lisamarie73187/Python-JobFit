import { Text } from '@/components/ui'
import type { ParseState } from '../types'

export interface ParseStatusProps {
  state: ParseState
}

export function ParseStatus({ state }: ParseStatusProps) {
  if (state.status === 'parsing') {
    return <Text tone="muted">Reading the post. This takes a few seconds.</Text>
  }
  if (state.status === 'saved') {
    return (
      <Text tone="success">
        Saved: {state.job.title} at {state.job.company}
      </Text>
    )
  }
  if (state.status === 'failed') return <Text tone="danger">{state.message}</Text>
  return null
}
