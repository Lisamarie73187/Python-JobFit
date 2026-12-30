import {
  Button,
  Card,
  Heading,
  HorizontalContainer,
  LiveRegion,
  Text,
  TextArea,
  VerticalContainer,
} from '@/components/ui'
import { ParseStatus } from './ParseStatus'
import { useParseJob } from './useParseJob'

export function ParseJobForm() {
  const { text, setText, state, isParsing, lengthWarning, submitLabel, canSubmit, submit } =
    useParseJob()

  return (
    <Card tone="tinted" padding="lg">
      <VerticalContainer gap="md">
        <Heading level={2}>Add a job opportunity</Heading>
        <TextArea
          label="Job post"
          value={text}
          onChange={setText}
          placeholder="Paste the full job description here..."
          rows={6}
          hideLabel
          disabled={isParsing}
        />
        {lengthWarning && (
          <Text size="sm" tone="danger">
            {lengthWarning}
          </Text>
        )}
        <HorizontalContainer gap="md">
          <Button onClick={submit} disabled={!canSubmit}>
            {submitLabel}
          </Button>
          <LiveRegion>
            <ParseStatus state={state} />
          </LiveRegion>
        </HorizontalContainer>
      </VerticalContainer>
    </Card>
  )
}
