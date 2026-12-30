import { Badge, HorizontalContainer } from '@/components/ui'
import type { FlagView } from '../../types'

export interface FlagListProps {
  flags: FlagView[]
}

export function FlagList({ flags }: FlagListProps) {
  if (flags.length === 0) return <Badge tone="success">No issues found</Badge>

  return (
    <HorizontalContainer gap="sm">
      {flags.map((flag) => (
        <Badge key={flag.key} tone={flag.tone}>
          {flag.label}
        </Badge>
      ))}
    </HorizontalContainer>
  )
}
