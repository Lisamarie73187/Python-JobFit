import type { JobSummary } from '@/types/api'

export interface JobListView {
  jobs: JobSummary[]
  countLabel: string
  pageNote: string | null
  emptyMessage: string
}
