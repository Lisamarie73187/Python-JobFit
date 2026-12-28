import type { AsyncState } from '@/types/asyncState'

export function toAsyncState<T>(data: T | null, error: string | null): AsyncState<T> {
  if (data !== null) return { status: 'success', data }
  if (error !== null) return { status: 'error', message: error }
  return { status: 'loading' }
}
