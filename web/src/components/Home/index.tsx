import { Heading, Text, VerticalContainer } from '@/components/ui'
import { Jobs } from '@/components/Jobs'
import { HealthStatus } from './HealthStatus'

export function Home() {
  return (
    <VerticalContainer gap="md" padding="xl">
      <Heading level={1}>JobFit</Heading>
      <Text tone="muted">Tailor your real resume bullets to each job, with nothing made up.</Text>
      <HealthStatus />
      <Jobs />
    </VerticalContainer>
  )
}
