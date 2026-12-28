import { useEffect, useState } from 'react'
import { listJobs } from '@/services/jobs'
import type { JobPage, JobSort } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { errorMessage } from '@/utils/errorMessage'
import { toAsyncState } from '@/utils/toAsyncState'

interface UseJobsResult {
  state: AsyncState<JobPage>
  refreshError: string | null
  retry: () => void
  refresh: () => void
}

export function useJobs(sort: JobSort = 'newest'): UseJobsResult {
  const [page, setPage] = useState<JobPage | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [reloadKey, setReloadKey] = useState(0)

  useEffect(() => {
    let ignore = false
    listJobs({ sort }).then(
      (data) => {
        if (ignore) return
        setPage(data)
        setError(null)
      },
      (caught: unknown) => {
        if (!ignore) setError(errorMessage(caught))
      },
    )
    return () => {
      ignore = true
    }
  }, [sort, reloadKey])

  function retry(): void {
    setError(null)
    setReloadKey((key) => key + 1)
  }

  function refresh(): void {
    setReloadKey((key) => key + 1)
  }

  return {
    state: toAsyncState(page, error),
    refreshError: page === null ? null : error,
    retry,
    refresh,
  }
}
