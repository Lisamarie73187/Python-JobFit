import type { TextTone } from '@/styles/tokens'
import type { TailorState } from '../TailorResults/types'

interface TailorStatusView {
  text: string
  tone: TextTone
}

function progress(ready: number, total: number | null): string {
  if (total === null) return 'Tailoring your bullets. This can take a minute.'
  if (total === 0) return 'No bullets matched this job.'
  return `${ready} of ${total} ready…`
}

type Views = {
  [K in TailorState['status']]: (state: Extract<TailorState, { status: K }>) => TailorStatusView
}

const VIEWS: Views = {
  idle: () => ({ text: 'Under 1¢ a run', tone: 'muted' }),
  tailoring: (state) => ({ text: progress(state.suggestions.length, state.total), tone: 'muted' }),
  done: (state) => ({ text: `${state.suggestions.length} ready`, tone: 'success' }),
  failed: (state) => ({ text: state.message, tone: 'danger' }),
}

type AnyView = (state: TailorState) => TailorStatusView

export function useTailorStatus(state: TailorState): TailorStatusView {
  const view = VIEWS[state.status] as AnyView
  return view(state)
}
