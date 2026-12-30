import { VerticalContainer } from '@/components/ui'
import type { SavedJob } from '@/types/api'
import { JobHeader } from '../JobHeader'
import { JobTabs } from '../JobTabs'
import { TailorResults } from '../TailorResults'
import { useTailor } from '../TailorResults/useTailor'

export interface JobDetailViewProps {
  job: SavedJob
}

export function JobDetailView({ job }: JobDetailViewProps) {
  const { state, isTailoring, buttonLabel, tailor } = useTailor(job.id)

  return (
    <VerticalContainer gap="lg">
      <JobHeader
        job={job}
        tailorState={state}
        tailorLabel={buttonLabel}
        isTailoring={isTailoring}
        onTailor={tailor}
      />
      <TailorResults state={state} />
      <JobTabs job={job} />
    </VerticalContainer>
  )
}
