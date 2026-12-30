import { Card, Text } from '@/components/ui'

export function NoJobSelected() {
  return (
    <Card padding="lg">
      <Text tone="muted">Pick a job to see the details.</Text>
    </Card>
  )
}
