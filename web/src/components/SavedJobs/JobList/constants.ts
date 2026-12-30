import type { SelectOption } from '@/components/ui'
import type { JobSort } from '@/types/api'

export const SORT_OPTIONS: SelectOption<JobSort>[] = [
  { value: 'newest', label: 'Recently added' },
  { value: 'oldest', label: 'Oldest first' },
]

export const NO_JOBS_MESSAGE = 'No saved jobs yet. Paste a job post to add one.'

export const SEARCH_DELAY_MS = 300
