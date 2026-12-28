import type { AsyncState } from '@/types/asyncState'

export function mapAsyncState<T, U>(state: AsyncState<T>, map: (data: T) => U): AsyncState<U> {
  if (state.status !== 'success') return state
  return { status: 'success', data: map(state.data) }
}
