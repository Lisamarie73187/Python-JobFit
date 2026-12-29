import { List, ListItem, Text } from '@/components/ui'

export interface RequirementItemsProps {
  items: string[]
}

export function RequirementItems({ items }: RequirementItemsProps) {
  if (items.length === 0) return <Text tone="muted">None listed</Text>

  return (
    <List gap="xs">
      {items.map((item) => (
        <ListItem key={item}>
          <Text>{item}</Text>
        </ListItem>
      ))}
    </List>
  )
}
