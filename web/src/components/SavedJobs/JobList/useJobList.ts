import { useState } from 'react'
import { useDebouncedValue } from '@/hooks/useDebouncedValue'
import { useJobs } from '@/hooks/useJobs'
import type { JobPage, JobSort } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { mapAsyncState } from '@/utils/mapAsyncState'
import { NO_JOBS_MESSAGE, SEARCH_DELAY_MS } from './constants'
import type { JobListView } from './types'

interface UseJobListResult {
  state: AsyncState<JobListView>
  refreshError: string | null
  retry: () => void
  search: string
  setSearch: (search: string) => void
  sort: JobSort
  setSort: (sort: JobSort) => void
}

function countLabel(total: number, searching: boolean): string {
  if (searching) return total === 1 ? '1 match' : `${total} matches`
  return total === 1 ? '1 job' : `${total} jobs`
}

function toJobListView({ items, total }: JobPage, search: string): JobListView {
  return {
    jobs: items,
    countLabel: countLabel(total, search !== ''),
    pageNote: total > items.length ? `Showing the first ${items.length} of ${total}.` : null,
    emptyMessage: search ? `No jobs match "${search}".` : NO_JOBS_MESSAGE,
  }
}

export function useJobList(): UseJobListResult {
  const [search, setSearch] = useState('')
  const [sort, setSort] = useState<JobSort>('newest')
  const query = useDebouncedValue(search.trim(), SEARCH_DELAY_MS)
  const { state, refreshError, retry } = useJobs(sort, query)

  return {
    state: mapAsyncState(state, (page) => toJobListView(page, query)),
    refreshError,
    retry,
    search,
    setSearch,
    sort,
    setSort,
  }
}
