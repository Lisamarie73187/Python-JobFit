import { Card, Heading, VerticalContainer } from '@/components/ui'
import { SuggestionList } from './SuggestionList'
import type { TailorState } from './types'

export interface TailorResultsProps {
  state: TailorState
}

export function TailorResults({ state }: TailorResultsProps) {
  if (state.status !== 'done') return null

  return (
    <Card padding="lg">
      <VerticalContainer gap="md">
        <Heading level={2}>Tailored bullets</Heading>
        <SuggestionList suggestions={state.suggestions} />
      </VerticalContainer>
    </Card>
  )
}
