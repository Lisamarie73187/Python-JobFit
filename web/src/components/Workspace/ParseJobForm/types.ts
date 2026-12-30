import type { SavedJob } from '@/types/api'

export type ParseState =
  | { status: 'idle' }
  | { status: 'parsing' }
  | { status: 'saved'; job: SavedJob }
  | { status: 'failed'; message: string }
