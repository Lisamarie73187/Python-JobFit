import { type UseMutationResult, useMutation } from '@tanstack/react-query'
import { tailorJob } from '@/services/tailor'
import type { TailorResult } from '@/types/api'
import { errorMessage } from '@/utils/errorMessage'
import { BUTTON_LABELS, TAILOR_ERRORS } from './constants'
import type { TailorState } from './types'

interface UseTailorResult {
  state: TailorState
  isTailoring: boolean
  buttonLabel: string
  tailor: () => void
}

function toTailorState(mutation: UseMutationResult<TailorResult, Error, number>): TailorState {
  if (mutation.isPending) return { status: 'tailoring' }
  if (mutation.isError) {
    return { status: 'failed', message: errorMessage(mutation.error, TAILOR_ERRORS) }
  }
  if (mutation.isSuccess) return { status: 'done', suggestions: mutation.data.suggestions }
  return { status: 'idle' }
}

export function useTailor(jobId: number): UseTailorResult {
  const mutation = useMutation({ mutationFn: tailorJob })
  const state = toTailorState(mutation)

  function tailor(): void {
    if (!mutation.isPending) mutation.mutate(jobId)
  }

  return {
    state,
    isTailoring: mutation.isPending,
    buttonLabel: BUTTON_LABELS[state.status],
    tailor,
  }
}
