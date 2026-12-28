import { Badge, HorizontalContainer, Text } from '@/components/ui'
import { useHealth } from './useHealth'

/** Shows whether the FastAPI backend is reachable. */
export function HealthStatus() {
  const health = useHealth()

  if (health.status === 'loading') return <Text tone="muted">Checking the API…</Text>
  if (health.status === 'error') return <Text tone="danger">{health.message}</Text>

  return (
    <HorizontalContainer gap="sm">
      <Text>API status</Text>
      <Badge tone="success">{health.data.status}</Badge>
    </HorizontalContainer>
  )
}
