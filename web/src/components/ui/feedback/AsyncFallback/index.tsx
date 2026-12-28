import type { ComponentType } from 'react'
import type { FallbackState } from '@/types/asyncState'
import { Button } from '../../buttons/Button'
import { VerticalContainer } from '../../layout/VerticalContainer'
import { Text } from '../../text/Text'
import { CardsSkeleton } from './CardsSkeleton'
import { LinesSkeleton } from './LinesSkeleton'

export type FallbackVariant = 'lines' | 'cards'

const LOADING_VIEWS: Record<FallbackVariant, ComponentType> = {
  lines: LinesSkeleton,
  cards: CardsSkeleton,
}

export interface AsyncFallbackProps {
  state: FallbackState
  onRetry: () => void
  variant?: FallbackVariant
}

export function AsyncFallback({ state, onRetry, variant = 'lines' }: AsyncFallbackProps) {
  const LoadingView = LOADING_VIEWS[variant]

  if (state.status === 'loading') return <LoadingView />

  return (
    <VerticalContainer gap="sm" align="start">
      <Text tone="danger">{state.message}</Text>
      <Button variant="secondary" onClick={onRetry}>
        Try again
      </Button>
    </VerticalContainer>
  )
}
