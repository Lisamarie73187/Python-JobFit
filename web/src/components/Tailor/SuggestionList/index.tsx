import { List, ListItem, Text } from '@/components/ui'
import type { Suggestion } from '@/types/api'
import { SuggestionCard } from '../SuggestionCard'

export interface SuggestionListProps {
  suggestions: Suggestion[]
}

export function SuggestionList({ suggestions }: SuggestionListProps) {
  if (suggestions.length === 0) {
    return <Text tone="muted">None of your bullets matched this job.</Text>
  }

  return (
    <List gap="md">
      {suggestions.map((suggestion) => (
        <ListItem key={suggestion.source_id}>
          <SuggestionCard suggestion={suggestion} />
        </ListItem>
      ))}
    </List>
  )
}
