import { Heading, VerticalContainer } from '@/components/ui'
import { RequirementItems } from './RequirementItems'

export interface RequirementListProps {
  title: string
  items?: string[]
}

export function RequirementList({ title, items = [] }: RequirementListProps) {
  return (
    <VerticalContainer gap="sm">
      <Heading level={3}>{title}</Heading>
      <RequirementItems items={items} />
    </VerticalContainer>
  )
}
