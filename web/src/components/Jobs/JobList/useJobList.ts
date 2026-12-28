import { useJobs } from '@/hooks/useJobs'
import type { JobPage } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { mapAsyncState } from '@/utils/mapAsyncState'
import type { JobListView } from './types'

interface UseJobListResult {
  state: AsyncState<JobListView>
  refreshError: string | null
  retry: () => void
}

function toJobListView({ items, total }: JobPage): JobListView {
  return {
    jobs: items,
    countLabel: total > items.length ? `Showing ${items.length} of ${total} jobs` : null,
  }
}

export function useJobList(): UseJobListResult {
  const { state, refreshError, retry } = useJobs()
  return { state: mapAsyncState(state, toJobListView), refreshError, retry }
}
