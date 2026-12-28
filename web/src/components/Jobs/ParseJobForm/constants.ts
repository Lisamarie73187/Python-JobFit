import type { StatusMessages } from '@/utils/errorMessage'
import type { ParseState } from './types'

export const MAX_POST_CHARS = 50_000

export const PARSE_ERRORS: StatusMessages = {
  422: `That post is empty or longer than ${MAX_POST_CHARS.toLocaleString('en-US')} characters.`,
}

export const SUBMIT_LABELS: Record<ParseState['status'], string> = {
  idle: 'Parse and save',
  parsing: 'Parsing…',
  saved: 'Parse and save',
  failed: 'Parse and save',
}
