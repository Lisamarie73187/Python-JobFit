import { List, ListItem } from '@/components/ui'
import type { JobSummary } from '@/types/api'
import { JobCard } from '../JobCard'
import { JobListEmpty } from '../JobListEmpty'

export interface JobListItemsProps {
  jobs: JobSummary[]
  emptyMessage: string
}

export function JobListItems({ jobs, emptyMessage }: JobListItemsProps) {
  if (jobs.length === 0) return <JobListEmpty message={emptyMessage} />

  return (
    <List gap="md">
      {jobs.map((job) => (
        <ListItem key={job.id}>
          <JobCard job={job} />
        </ListItem>
      ))}
    </List>
  )
}
