import type { MarkKind } from '@/components/ui'
import type { StatusTone } from '@/styles/tokens'
import type { Suggestion } from '@/types/api'

export type TailorState =
  | { status: 'idle' }
  | { status: 'tailoring'; total: number | null; suggestions: Suggestion[] }
  | { status: 'done'; suggestions: Suggestion[] }
  | { status: 'failed'; message: string; suggestions: Suggestion[] }

export interface DiffPart {
  key: string
  text: string
  mark: MarkKind
}

export interface FlagView {
  key: string
  label: string
  tone: StatusTone
}
