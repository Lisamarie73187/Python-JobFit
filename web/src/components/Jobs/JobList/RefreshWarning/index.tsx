import { Button, HorizontalContainer, Text } from '@/components/ui'

interface RefreshWarningProps {
  message: string
  onRetry: () => void
}

export function RefreshWarning({ message, onRetry }: RefreshWarningProps) {
  return (
    <HorizontalContainer gap="sm" align="center">
      <Text size="sm" tone="warning">
        Couldn't refresh the list: {message}
      </Text>
      <Button variant="secondary" onClick={onRetry}>
        Try again
      </Button>
    </HorizontalContainer>
  )
}
