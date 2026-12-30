import { useState } from 'react'
import type { JobTab } from './types'

interface UseJobTabsResult {
  tab: JobTab
  setTab: (tab: JobTab) => void
}

export function useJobTabs(): UseJobTabsResult {
  const [tab, setTab] = useState<JobTab>('overview')
  return { tab, setTab }
}
