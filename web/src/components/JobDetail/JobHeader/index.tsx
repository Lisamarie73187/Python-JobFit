import {
  Avatar,
  Button,
  Heading,
  HorizontalContainer,
  LiveRegion,
  MetaItem,
  MetaRow,
  Text,
  VerticalContainer,
} from '@/components/ui'
import type { SavedJob } from '@/types/api'
import type { TailorState } from '../TailorResults/types'
import { TailorStatus } from '../TailorStatus'
import { useJobHeader } from './useJobHeader'

export interface JobHeaderProps {
  job: SavedJob
  tailorState: TailorState
  tailorLabel: string
  isTailoring: boolean
  onTailor: () => void
}

export function JobHeader({
  job,
  tailorState,
  tailorLabel,
  isTailoring,
  onTailor,
}: JobHeaderProps) {
  const { letter, avatarTone, place, salary, savedOn } = useJobHeader(job)

  return (
    <VerticalContainer gap="md">
      <HorizontalContainer justify="between" align="start" noWrap>
        <HorizontalContainer gap="md" noWrap>
          <Avatar letter={letter} tone={avatarTone} size="lg" />
          <VerticalContainer gap="xs">
            <Heading level={1}>{job.title}</Heading>
            <Text size="lg" tone="muted">
              {job.company}
            </Text>
          </VerticalContainer>
        </HorizontalContainer>
        <VerticalContainer gap="xs" align="end">
          <Button onClick={onTailor} disabled={isTailoring} iconAfter="arrowRight">
            {tailorLabel}
          </Button>
          <LiveRegion>
            <TailorStatus state={tailorState} />
          </LiveRegion>
        </VerticalContainer>
      </HorizontalContainer>
      <MetaRow>
        {place && <MetaItem icon="mapPin" text={place} />}
        {salary && <MetaItem icon="briefcase" text={salary} />}
        <MetaItem icon="calendar" text={savedOn} />
      </MetaRow>
    </VerticalContainer>
  )
}
