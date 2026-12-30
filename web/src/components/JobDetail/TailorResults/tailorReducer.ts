import type { TailorEvent } from '@/services/tailor'
import type { Suggestion } from '@/types/api'
import { STREAM_ENDED_EARLY } from './constants'
import type { TailorState } from './types'

export type TailorAction =
  | TailorEvent
  | { type: 'begin' }
  | { type: 'fail'; message: string }
  | { type: 'ended' }

type Handlers = {
  [K in TailorAction['type']]: (
    state: TailorState,
    action: Extract<TailorAction, { type: K }>,
  ) => TailorState
}

type AnyHandler = (state: TailorState, action: TailorAction) => TailorState

export function suggestionsOf(state: TailorState): Suggestion[] {
  return state.status === 'idle' ? [] : state.suggestions
}

const HANDLERS: Handlers = {
  begin: () => ({ status: 'tailoring', total: null, suggestions: [] }),
  start: (state, { data }) =>
    state.status === 'tailoring' ? { ...state, total: data.total } : state,
  suggestion: (state, { data }) =>
    state.status === 'tailoring' ? { ...state, suggestions: [...state.suggestions, data] } : state,
  done: (state) => ({ status: 'done', suggestions: suggestionsOf(state) }),
  error: (state, { data }) => ({
    status: 'failed',
    message: data.detail,
    suggestions: suggestionsOf(state),
  }),
  fail: (state, { message }) => ({ status: 'failed', message, suggestions: suggestionsOf(state) }),
  ended: (state) =>
    state.status === 'tailoring'
      ? { status: 'failed', message: STREAM_ENDED_EARLY, suggestions: state.suggestions }
      : state,
}

export function tailorReducer(state: TailorState, action: TailorAction): TailorState {
  const handler = HANDLERS[action.type] as AnyHandler
  return handler(state, action)
}
