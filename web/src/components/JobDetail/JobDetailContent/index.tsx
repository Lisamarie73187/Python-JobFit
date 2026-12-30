import { AsyncFallback } from '@/components/ui'
import type { SavedJob } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { JobDetailView } from '../JobDetailView'

export interface JobDetailContentProps {
  state: AsyncState<SavedJob>
  onRetry: () => void
}

export function JobDetailContent({ state, onRetry }: JobDetailContentProps) {
  if (state.status !== 'success') return <AsyncFallback state={state} onRetry={onRetry} />
  return <JobDetailView key={state.data.id} job={state.data} />
}
