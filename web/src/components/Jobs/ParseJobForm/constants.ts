import type { StatusMessages } from '@/utils/errorMessage'

export const MAX_POST_CHARS = 50_000

export const PARSE_ERRORS: StatusMessages = {
  422: `That post is empty or longer than ${MAX_POST_CHARS.toLocaleString('en-US')} characters.`,
}
