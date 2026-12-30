import { Text, VerticalContainer } from '@/components/ui'
import type { SavedJob } from '@/types/api'
import { RequirementPanel } from './RequirementPanel'
import { useJobOverview } from './useJobOverview'

export interface JobOverviewProps {
  job: SavedJob
}

export function JobOverview({ job }: JobOverviewProps) {
  const { groups, matchError } = useJobOverview(job)

  return (
    <VerticalContainer gap="lg">
      {matchError && (
        <Text size="sm" tone="warning">
          {matchError}
        </Text>
      )}
      {groups.map((group) => (
        <RequirementPanel key={group.title} group={group} />
      ))}
    </VerticalContainer>
  )
}
