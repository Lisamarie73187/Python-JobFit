import { Badge, HorizontalContainer, Text, VerticalContainer } from '@/components/ui'
import type { JobSummary } from '@/types/api'
import { useJobMeta } from './useJobMeta'

export interface JobMetaProps {
  job: JobSummary
}

export function JobMeta({ job }: JobMetaProps) {
  const { subtitle, salary, savedOn } = useJobMeta(job)

  return (
    <VerticalContainer gap="xs">
      <Text tone="muted">{subtitle}</Text>
      <HorizontalContainer gap="sm" align="center">
        {job.remote && <Badge>Remote</Badge>}
        {salary && <Text size="sm">{salary}</Text>}
        <Text size="sm" tone="muted">
          {savedOn}
        </Text>
      </HorizontalContainer>
    </VerticalContainer>
  )
}
