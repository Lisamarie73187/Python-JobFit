import { useState } from 'react'
import { parseJob } from '@/services/jobs'
import type { SavedJob } from '@/types/api'
import { codePointLength } from '@/utils/codePointLength'
import { errorMessage } from '@/utils/errorMessage'
import { MAX_POST_CHARS, PARSE_ERRORS } from './constants'
import type { ParseState } from './types'

interface UseParseJobResult {
  text: string
  setText: (text: string) => void
  state: ParseState
  tooLong: boolean
  canSubmit: boolean
  submit: () => void
}

export function useParseJob(onParsed: (job: SavedJob) => void): UseParseJobResult {
  const [text, setText] = useState('')
  const [state, setState] = useState<ParseState>({ status: 'idle' })

  const post = text.trim()
  const tooLong = codePointLength(post) > MAX_POST_CHARS
  const canSubmit = post !== '' && !tooLong && state.status !== 'parsing'

  function submit(): void {
    if (!canSubmit) return
    setState({ status: 'parsing' })
    parseJob(post).then(
      (job) => {
        setText('')
        setState({ status: 'saved', job })
        onParsed(job)
      },
      (error: unknown) => {
        setState({ status: 'failed', message: errorMessage(error, PARSE_ERRORS) })
      },
    )
  }

  return { text, setText, state, tooLong, canSubmit, submit }
}
