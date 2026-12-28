import { List, ListItem } from '@/components/ui'
import type { JobSummary } from '@/types/api'
import { JobCard } from '../JobCard'
import { JobListEmpty } from '../JobListEmpty'

export interface JobListItemsProps {
  jobs: JobSummary[]
}

export function JobListItems({ jobs }: JobListItemsProps) {
  if (jobs.length === 0) return <JobListEmpty />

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
