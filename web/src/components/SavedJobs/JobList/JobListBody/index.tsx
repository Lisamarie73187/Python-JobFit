import { AsyncFallback, Text, VerticalContainer } from '@/components/ui'
import type { AsyncState } from '@/types/asyncState'
import { JobListItems } from '../JobListItems'
import type { JobListView } from '../types'

export interface JobListBodyProps {
  state: AsyncState<JobListView>
  onRetry: () => void
}

export function JobListBody({ state, onRetry }: JobListBodyProps) {
  if (state.status !== 'success') {
    return <AsyncFallback state={state} onRetry={onRetry} variant="cards" />
  }

  const { jobs, pageNote, emptyMessage } = state.data

  return (
    <VerticalContainer gap="sm">
      <JobListItems jobs={jobs} emptyMessage={emptyMessage} />
      {pageNote && (
        <Text size="sm" tone="muted">
          {pageNote}
        </Text>
      )}
    </VerticalContainer>
  )
}
