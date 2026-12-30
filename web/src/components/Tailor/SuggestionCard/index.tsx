import { Badge, Card, HorizontalContainer, Text, VerticalContainer } from '@/components/ui'
import type { Suggestion } from '@/types/api'
import { CopyButton } from './CopyButton'
import { DiffText } from './DiffText'
import { FlagList } from './FlagList'
import { useSuggestionCard } from './useSuggestionCard'

export interface SuggestionCardProps {
  suggestion: Suggestion
}

export function SuggestionCard({ suggestion }: SuggestionCardProps) {
  const { sourceLabel, diffParts, flags } = useSuggestionCard(suggestion)

  return (
    <Card>
      <VerticalContainer gap="sm">
        <HorizontalContainer justify="between">
          <Badge>{sourceLabel}</Badge>
          <CopyButton text={suggestion.suggested} />
        </HorizontalContainer>
        <DiffText parts={diffParts} />
        <Text size="sm" tone="muted">
          Why: {suggestion.reason}
        </Text>
        <FlagList flags={flags} />
      </VerticalContainer>
    </Card>
  )
}
