import { VerticalContainer } from '@/components/ui'
import { JobListBody } from './JobListBody'
import { JobListToolbar } from './JobListToolbar'
import { RefreshWarning } from './RefreshWarning'
import { useJobList } from './useJobList'

export function JobList() {
  const { state, refreshError, retry, search, setSearch, sort, setSort } = useJobList()
  const countLabel = state.status === 'success' ? state.data.countLabel : null

  return (
    <VerticalContainer gap="md">
      <JobListToolbar
        search={search}
        onSearchChange={setSearch}
        sort={sort}
        onSortChange={setSort}
        countLabel={countLabel}
      />
      {refreshError && <RefreshWarning message={refreshError} onRetry={retry} />}
      <JobListBody state={state} onRetry={retry} />
    </VerticalContainer>
  )
}
