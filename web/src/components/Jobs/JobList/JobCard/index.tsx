import { Badge, Card, Heading, HorizontalContainer, Text, VerticalContainer } from '@/components/ui'
import type { JobSummary } from '@/types/api'
import { useJobCard } from './useJobCard'

interface JobCardProps {
  job: JobSummary
}

export function JobCard({ job }: JobCardProps) {
  const { subtitle, salary, savedOn } = useJobCard(job)

  return (
    <Card>
      <VerticalContainer gap="xs">
        <Heading level={3}>{job.title}</Heading>
        <Text tone="muted">{subtitle}</Text>
        <HorizontalContainer gap="sm" align="center">
          {job.remote && <Badge>Remote</Badge>}
          {salary && <Text size="sm">{salary}</Text>}
          <Text size="sm" tone="muted">
            {savedOn}
          </Text>
        </HorizontalContainer>
      </VerticalContainer>
    </Card>
  )
}
