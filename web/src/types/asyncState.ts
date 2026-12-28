export type AsyncState<T> =
  | { status: 'loading' }
  | { status: 'error'; message: string }
  | { status: 'success'; data: T }

export type FallbackState = Exclude<AsyncState<never>, { status: 'success' }>
