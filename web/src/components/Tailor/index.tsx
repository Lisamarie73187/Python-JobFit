import {
  Button,
  Card,
  Heading,
  HorizontalContainer,
  LiveRegion,
  Text,
  VerticalContainer,
} from '@/components/ui'
import { SuggestionList } from './SuggestionList'
import { TailorStatus } from './TailorStatus'
import { useTailor } from './useTailor'

export interface TailorProps {
  jobId: number
}

export function Tailor({ jobId }: TailorProps) {
  const { state, isTailoring, buttonLabel, tailor } = useTailor(jobId)

  return (
    <Card>
      <VerticalContainer gap="md">
        <Heading level={3}>Tailored bullets</Heading>
        <Text size="sm" tone="muted">
          Each run calls Claude and costs under 1¢. Results are cached, so tailoring this job
          again is free.
        </Text>
        <HorizontalContainer gap="md">
          <Button onClick={tailor} disabled={isTailoring}>
            {buttonLabel}
          </Button>
          <LiveRegion>
            <TailorStatus state={state} />
          </LiveRegion>
        </HorizontalContainer>
        {state.status === 'done' && <SuggestionList suggestions={state.suggestions} />}
      </VerticalContainer>
    </Card>
  )
}
