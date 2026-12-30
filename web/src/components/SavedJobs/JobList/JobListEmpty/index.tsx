import { Text } from '@/components/ui'

export interface JobListEmptyProps {
  message: string
}

export function JobListEmpty({ message }: JobListEmptyProps) {
  return <Text tone="muted">{message}</Text>
}
