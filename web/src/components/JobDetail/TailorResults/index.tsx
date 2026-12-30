import { Card, Heading, VerticalContainer } from '@/components/ui'
import { SuggestionList } from './SuggestionList'
import { suggestionsOf } from './tailorReducer'
import type { TailorState } from './types'

export interface TailorResultsProps {
  state: TailorState
}

export function TailorResults({ state }: TailorResultsProps) {
  const suggestions = suggestionsOf(state)
  if (state.status !== 'done' && suggestions.length === 0) return null

  return (
    <Card padding="lg">
      <VerticalContainer gap="md">
        <Heading level={2}>Tailored bullets</Heading>
        <SuggestionList suggestions={suggestions} />
      </VerticalContainer>
    </Card>
  )
}
