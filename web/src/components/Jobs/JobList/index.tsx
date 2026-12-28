import { AsyncFallback, Text, VerticalContainer } from '@/components/ui'
import { JobListItems } from './JobListItems'
import { RefreshWarning } from './RefreshWarning'
import { useJobList } from './useJobList'

export function JobList() {
  const { state, refreshError, retry } = useJobList()

  if (state.status !== 'success') {
    return <AsyncFallback state={state} onRetry={retry} variant="cards" />
  }

  const { jobs, countLabel } = state.data

  return (
    <VerticalContainer gap="sm">
      {refreshError && <RefreshWarning message={refreshError} onRetry={retry} />}
      <JobListItems jobs={jobs} />
      {countLabel && (
        <Text size="sm" tone="muted">
          {countLabel}
        </Text>
      )}
    </VerticalContainer>
  )
}
