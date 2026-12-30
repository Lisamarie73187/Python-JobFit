import { useQuery } from '@tanstack/react-query'
import { getJobMatch } from '@/services/jobs'
import type { JobMatch } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { toAsyncState } from '@/utils/toAsyncState'
import { queryKeys } from './queryKeys'

export function useJobMatch(id: number): AsyncState<JobMatch> {
  const query = useQuery({ queryKey: queryKeys.jobMatch(id), queryFn: () => getJobMatch(id) })
  return toAsyncState(query)
}
