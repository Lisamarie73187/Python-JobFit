import { HorizontalContainer, SearchInput, Select, Text, VerticalContainer } from '@/components/ui'
import type { JobSort } from '@/types/api'
import { SORT_OPTIONS } from '../constants'

export interface JobListToolbarProps {
  search: string
  onSearchChange: (search: string) => void
  sort: JobSort
  onSortChange: (sort: JobSort) => void
  countLabel: string | null
}

export function JobListToolbar({
  search,
  onSearchChange,
  sort,
  onSortChange,
  countLabel,
}: JobListToolbarProps) {
  return (
    <VerticalContainer gap="md">
      <SearchInput
        label="Search saved jobs"
        value={search}
        onChange={onSearchChange}
        placeholder="Search saved jobs..."
      />
      <HorizontalContainer justify="between" noWrap>
        <Text weight="bold">{countLabel}</Text>
        <Select label="Sort jobs" value={sort} options={SORT_OPTIONS} onChange={onSortChange} />
      </HorizontalContainer>
    </VerticalContainer>
  )
}
