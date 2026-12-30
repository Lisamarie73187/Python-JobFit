import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { listJobs } from '@/services/jobs'
import type { JobPage, JobSort } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { errorMessage } from '@/utils/errorMessage'
import { toAsyncState } from '@/utils/toAsyncState'
import { queryKeys } from './queryKeys'

interface UseJobsResult {
  state: AsyncState<JobPage>
  refreshError: string | null
  retry: () => void
}

export function useJobs(sort: JobSort = 'newest', search = ''): UseJobsResult {
  const query = useQuery({
    queryKey: queryKeys.jobList(sort, search),
    queryFn: () => listJobs({ sort, q: search || undefined }),
    placeholderData: keepPreviousData,
  })

  function retry(): void {
    void query.refetch()
  }

  return {
    state: toAsyncState(query),
    refreshError:
      query.isRefetchError && !query.isFetching ? errorMessage(query.error) : null,
    retry,
  }
}
