import { ApiError } from './apiError'

export type StatusMessages = Partial<Record<number, string>>

export function errorMessage(error: unknown, byStatus: StatusMessages = {}): string {
  if (error instanceof ApiError) return byStatus[error.status] ?? error.message
  if (error instanceof TypeError) return "Couldn't reach the API. Is the server running?"
  if (error instanceof Error) return error.message
  return 'Something went wrong.'
}
