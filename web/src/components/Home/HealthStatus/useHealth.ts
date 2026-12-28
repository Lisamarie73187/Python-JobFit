import { useQuery } from '@tanstack/react-query'
import { queryKeys } from '@/hooks/queryKeys'
import { getHealth } from '@/services/health'
import type { HealthResponse } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { toAsyncState } from '@/utils/toAsyncState'

export function useHealth(): AsyncState<HealthResponse> {
  const query = useQuery({ queryKey: queryKeys.health, queryFn: getHealth })
  return toAsyncState(query)
}
