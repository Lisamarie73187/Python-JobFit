import { JobMeta } from '@/components/JobMeta'
import { Card, Heading, Link, VerticalContainer } from '@/components/ui'
import type { JobSummary } from '@/types/api'
import { routes } from '@/utils/routes'

interface JobCardProps {
  job: JobSummary
}

export function JobCard({ job }: JobCardProps) {
  return (
    <Card>
      <VerticalContainer gap="xs">
        <Heading level={3}>
          <Link to={routes.job(job.id)} variant="plain">
            {job.title}
          </Link>
        </Heading>
        <JobMeta job={job} />
      </VerticalContainer>
    </Card>
  )
}
