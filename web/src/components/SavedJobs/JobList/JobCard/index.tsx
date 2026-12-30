import {
  Avatar,
  Badge,
  CardLink,
  HorizontalContainer,
  Icon,
  Text,
  VerticalContainer,
} from '@/components/ui'
import type { JobSummary } from '@/types/api'
import { useJobCard } from './useJobCard'

interface JobCardProps {
  job: JobSummary
}

export function JobCard({ job }: JobCardProps) {
  const { to, letter, avatarTone, salary } = useJobCard(job)

  return (
    <CardLink to={to}>
      <HorizontalContainer gap="md" justify="between" noWrap>
        <HorizontalContainer gap="md" noWrap>
          <Avatar letter={letter} tone={avatarTone} />
          <VerticalContainer gap="xs">
            <Text weight="bold">{job.title}</Text>
            <Text size="sm" tone="muted">
              {job.company}
            </Text>
            <HorizontalContainer gap="sm">
              {job.remote && <Badge>Remote</Badge>}
              {salary && <Text size="sm">{salary}</Text>}
            </HorizontalContainer>
          </VerticalContainer>
        </HorizontalContainer>
        <Icon name="chevronRight" />
      </HorizontalContainer>
    </CardLink>
  )
}
