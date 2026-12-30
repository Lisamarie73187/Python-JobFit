import type { JobSort } from '@/types/api'

export const queryKeys = {
  health: ['health'],
  jobs: ['jobs'],
  jobList: (sort: JobSort, search: string) => ['jobs', 'list', sort, search],
  job: (id: number | null) => ['jobs', 'detail', id],
  jobMatch: (id: number) => ['jobs', 'match', id],
} as const
