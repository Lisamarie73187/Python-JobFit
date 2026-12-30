import { Badge, DividedListItem, Grow, Icon, Text } from '@/components/ui'
import { STATUS_LOOKS } from '../../constants'
import type { RequirementRowView } from '../../types'

export interface RequirementRowProps {
  row: RequirementRowView
}

export function RequirementRow({ row }: RequirementRowProps) {
  const look = STATUS_LOOKS[row.status]

  return (
    <DividedListItem>
      <Icon name={look.icon} tone={look.iconTone} />
      <Grow>
        <Text>{row.text}</Text>
      </Grow>
      <Badge tone={look.badgeTone}>{look.label}</Badge>
    </DividedListItem>
  )
}
