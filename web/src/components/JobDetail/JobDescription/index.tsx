import { Card, Text } from '@/components/ui'
import type { SavedJob } from '@/types/api'

export interface JobDescriptionProps {
  job: SavedJob
}

export function JobDescription({ job }: JobDescriptionProps) {
  return (
    <Card padding="lg">
      <Text preserveLines>{job.raw_text}</Text>
    </Card>
  )
}
