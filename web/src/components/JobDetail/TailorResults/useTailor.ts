import { useEffect, useReducer, useRef } from 'react'
import { streamTailor } from '@/services/tailor'
import { errorMessage } from '@/utils/errorMessage'
import { BUTTON_LABELS, TAILOR_ERRORS } from './constants'
import { tailorReducer } from './tailorReducer'
import type { TailorState } from './types'

interface UseTailorResult {
  state: TailorState
  isTailoring: boolean
  buttonLabel: string
  tailor: () => void
}

export function useTailor(jobId: number): UseTailorResult {
  const [state, dispatch] = useReducer(tailorReducer, { status: 'idle' })
  const controller = useRef<AbortController | null>(null)
  const isTailoring = state.status === 'tailoring'

  useEffect(() => () => controller.current?.abort(), [])

  function tailor(): void {
    if (isTailoring) return
    const current = new AbortController()
    controller.current = current
    dispatch({ type: 'begin' })
    streamTailor(
      jobId,
      (event) => {
        if (!current.signal.aborted) dispatch(event)
      },
      current.signal,
    ).then(
      () => {
        if (!current.signal.aborted) dispatch({ type: 'ended' })
      },
      (error: unknown) => {
        if (!current.signal.aborted) {
          dispatch({ type: 'fail', message: errorMessage(error, TAILOR_ERRORS) })
        }
      },
    )
  }

  return { state, isTailoring, buttonLabel: BUTTON_LABELS[state.status], tailor }
}
