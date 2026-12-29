import { skipToken, useQuery } from '@tanstack/react-query'
import { getJob } from '@/services/jobs'
import type { SavedJob } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import type { StatusMessages } from '@/utils/errorMessage'
import { toAsyncState } from '@/utils/toAsyncState'
import { queryKeys } from './queryKeys'

const JOB_NOT_FOUND = "That job doesn't exist. It may have been deleted."

const JOB_ERRORS: StatusMessages = { 404: JOB_NOT_FOUND }

interface UseJobResult {
  state: AsyncState<SavedJob>
  retry: () => void
}

export function useJob(id: number | null): UseJobResult {
  const query = useQuery({
    queryKey: queryKeys.job(id),
    queryFn: id === null ? skipToken : () => getJob(id),
  })

  function retry(): void {
    void query.refetch()
  }

  if (id === null) return { state: { status: 'error', message: JOB_NOT_FOUND }, retry }
  return { state: toAsyncState(query, JOB_ERRORS), retry }
}
