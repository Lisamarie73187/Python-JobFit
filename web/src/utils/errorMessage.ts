/** A readable message for anything a failed API call can throw. */
export function errorMessage(error: unknown): string {
  // fetch throws a TypeError when it can't reach the server at all.
  if (error instanceof TypeError) return "Couldn't reach the API. Is the server running?"
  if (error instanceof Error) return error.message
  return 'Something went wrong.'
}
