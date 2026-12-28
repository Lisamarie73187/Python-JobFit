import type { JobSort } from '@/types/api'

export const queryKeys = {
  health: ['health'],
  jobs: ['jobs'],
  jobList: (sort: JobSort) => ['jobs', 'list', sort],
} as const
