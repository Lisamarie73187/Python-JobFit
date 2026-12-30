import type { ComponentType } from 'react'
import type { TabOption } from '@/components/ui'
import type { SavedJob } from '@/types/api'
import { JobDescription } from '../JobDescription'
import { JobOverview } from '../JobOverview'
import type { JobTab } from './types'

export const JOB_TABS: TabOption<JobTab>[] = [
  { value: 'overview', label: 'Overview' },
  { value: 'description', label: 'Job description' },
]

export const JOB_PANELS: Record<JobTab, ComponentType<{ job: SavedJob }>> = {
  overview: JobOverview,
  description: JobDescription,
}
