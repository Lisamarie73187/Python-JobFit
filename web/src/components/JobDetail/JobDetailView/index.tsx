import { JobMeta } from '@/components/JobMeta'
import { Tailor } from '@/components/Tailor'
import { Heading, VerticalContainer } from '@/components/ui'
import type { SavedJob } from '@/types/api'
import { OriginalPost } from '../OriginalPost'
import { RequirementList } from '../RequirementList'

export interface JobDetailViewProps {
  job: SavedJob
}

export function JobDetailView({ job }: JobDetailViewProps) {
  return (
    <VerticalContainer gap="lg">
      <VerticalContainer gap="xs">
        <Heading level={2}>{job.title}</Heading>
        <JobMeta job={job} />
      </VerticalContainer>
      <RequirementList title="Must-haves" items={job.must_haves} />
      <RequirementList title="Nice-to-haves" items={job.nice_to_haves} />
      <Tailor jobId={job.id} />
      <OriginalPost text={job.raw_text} />
    </VerticalContainer>
  )
}
