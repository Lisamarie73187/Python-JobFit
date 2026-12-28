import { Heading, Text, VerticalContainer } from '@/components/ui'
import { HealthStatus } from './HealthStatus'

/** The landing screen. For now: the app name and whether the API is up. */
export function Home() {
  return (
    <VerticalContainer gap="md" padding="xl">
      <Heading level={1}>JobFit</Heading>
      <Text tone="muted">Tailor your real resume bullets to each job, with nothing made up.</Text>
      <HealthStatus />
    </VerticalContainer>
  )
}
