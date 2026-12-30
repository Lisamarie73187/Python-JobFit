import { type UseMutationResult, useMutation, useQueryClient } from '@tanstack/react-query'
import { useState } from 'react'
import { queryKeys } from '@/hooks/queryKeys'
import { parseJob } from '@/services/jobs'
import type { SavedJob } from '@/types/api'
import { codePointLength } from '@/utils/codePointLength'
import { errorMessage } from '@/utils/errorMessage'
import { MAX_POST_CHARS, PARSE_ERRORS, SUBMIT_LABELS } from './constants'
import type { ParseState } from './types'

interface UseParseJobResult {
  text: string
  setText: (text: string) => void
  state: ParseState
  isParsing: boolean
  lengthWarning: string | null
  submitLabel: string
  canSubmit: boolean
  submit: () => void
}

function toParseState(mutation: UseMutationResult<SavedJob, Error, string>): ParseState {
  if (mutation.isPending) return { status: 'parsing' }
  if (mutation.isError) {
    return { status: 'failed', message: errorMessage(mutation.error, PARSE_ERRORS) }
  }
  if (mutation.isSuccess) return { status: 'saved', job: mutation.data }
  return { status: 'idle' }
}

function lengthWarningFor(length: number): string | null {
  if (length <= MAX_POST_CHARS) return null
  const limit = MAX_POST_CHARS.toLocaleString('en-US')
  return `This post is ${length.toLocaleString('en-US')} characters. The limit is ${limit}.`
}

export function useParseJob(): UseParseJobResult {
  const queryClient = useQueryClient()
  const [text, setText] = useState('')
  const mutation = useMutation({
    mutationFn: parseJob,
    onSuccess: () => {
      setText('')
      void queryClient.invalidateQueries({ queryKey: queryKeys.jobs })
    },
  })

  const post = text.trim()
  const lengthWarning = lengthWarningFor(codePointLength(post))
  const canSubmit = post !== '' && lengthWarning === null && !mutation.isPending
  const state = toParseState(mutation)

  function submit(): void {
    if (canSubmit) mutation.mutate(post)
  }

  return {
    text,
    setText,
    state,
    isParsing: mutation.isPending,
    lengthWarning,
    submitLabel: SUBMIT_LABELS[state.status],
    canSubmit,
    submit,
  }
}
