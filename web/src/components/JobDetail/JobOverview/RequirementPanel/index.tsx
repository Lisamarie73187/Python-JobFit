import {
  Badge,
  DividedList,
  Heading,
  HorizontalContainer,
  Panel,
  PanelBody,
  PanelHeader,
  Text,
} from '@/components/ui'
import type { RequirementGroupView } from '../types'
import { RequirementRow } from './RequirementRow'

export interface RequirementPanelProps {
  group: RequirementGroupView
}

export function RequirementPanel({ group }: RequirementPanelProps) {
  return (
    <Panel>
      <PanelHeader>
        <Heading level={2}>{group.title}</Heading>
        <HorizontalContainer gap="sm">
          {group.matchedLabel && (
            <Badge tone="success" icon="circleCheck">
              {group.matchedLabel}
            </Badge>
          )}
          {group.missingLabel && (
            <Badge tone="warning" icon="circleAlert">
              {group.missingLabel}
            </Badge>
          )}
        </HorizontalContainer>
      </PanelHeader>
      <PanelBody>
        <RequirementRows group={group} />
      </PanelBody>
    </Panel>
  )
}

function RequirementRows({ group }: RequirementPanelProps) {
  if (group.rows.length === 0) return <Text tone="muted">None listed</Text>

  return (
    <DividedList>
      {group.rows.map((row) => (
        <RequirementRow key={row.key} row={row} />
      ))}
    </DividedList>
  )
}
