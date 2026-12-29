import type { UseQueryResult } from '@tanstack/react-query'
import type { AsyncState } from '@/types/asyncState'
import { errorMessage, type StatusMessages } from './errorMessage'

export function toAsyncState<T>(
  query: UseQueryResult<T>,
  byStatus: StatusMessages = {},
): AsyncState<T> {
  if (query.data !== undefined) return { status: 'success', data: query.data }
  if (query.isError && !query.isFetching) {
    return { status: 'error', message: errorMessage(query.error, byStatus) }
  }
  return { status: 'loading' }
}
