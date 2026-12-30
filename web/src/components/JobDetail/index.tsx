import { JobDetailContent } from './JobDetailContent'
import { useJobDetail } from './useJobDetail'

export function JobDetail() {
  const { state, retry } = useJobDetail()

  return <JobDetailContent state={state} onRetry={retry} />
}
