import { client } from '@/api/client'
import type {
  ErrorResponse,
  Suggestion,
  TailorDoneEvent,
  TailorStartEvent,
} from '@/types/api'
import { ApiError, unwrap } from '@/utils/apiError'
import { type SseMessage, splitSse } from '@/utils/parseSse'

export type TailorEvent =
  | { type: 'start'; data: TailorStartEvent }
  | { type: 'suggestion'; data: Suggestion }
  | { type: 'done'; data: TailorDoneEvent }
  | { type: 'error'; data: ErrorResponse }

const EVENT_PARSERS: Record<TailorEvent['type'], (data: string) => TailorEvent> = {
  start: (data) => ({ type: 'start', data: JSON.parse(data) as TailorStartEvent }),
  suggestion: (data) => ({ type: 'suggestion', data: JSON.parse(data) as Suggestion }),
  done: (data) => ({ type: 'done', data: JSON.parse(data) as TailorDoneEvent }),
  error: (data) => ({ type: 'error', data: JSON.parse(data) as ErrorResponse }),
}

function isEventType(name: string): name is TailorEvent['type'] {
  return name in EVENT_PARSERS
}

function toTailorEvent({ event, data }: SseMessage): TailorEvent | null {
  return isEventType(event) ? EVENT_PARSERS[event](data) : null
}

export async function streamTailor(
  jobId: number,
  onEvent: (event: TailorEvent) => void,
  signal: AbortSignal,
): Promise<void> {
  const result = await client.POST('/tailor/stream', {
    body: { job_id: jobId },
    parseAs: 'stream',
    signal,
  })
  const stream = unwrap(result)
  if (stream === null) throw new ApiError(result.response.status, 'The stream had no body.')

  const reader = stream.pipeThrough(new TextDecoderStream()).getReader()
  let buffer = ''
  for (;;) {
    const { value, done } = await reader.read()
    if (done) return
    const { messages, rest } = splitSse(buffer + value)
    buffer = rest
    for (const message of messages) {
      const event = toTailorEvent(message)
      if (event) onEvent(event)
    }
  }
}
