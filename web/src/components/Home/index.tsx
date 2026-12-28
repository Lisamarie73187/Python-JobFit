import { Heading, Text, VerticalContainer } from '@/components/ui'
import { HealthStatus } from './HealthStatus'

export function Home() {
  return (
    <VerticalContainer gap="md" padding="xl">
      <Heading level={1}>JobFit</Heading>
      <Text tone="muted">Tailor your real resume bullets to each job, with nothing made up.</Text>
      <HealthStatus />
    </VerticalContainer>
  )
}
