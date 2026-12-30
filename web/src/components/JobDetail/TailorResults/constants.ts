import type { MarkKind } from '@/components/ui'
import type { CopyStatus } from '@/hooks/useCopyToClipboard'
import type { StatusTone } from '@/styles/tokens'
import type { DiffSegment, Flag } from '@/types/api'
import type { StatusMessages } from '@/utils/errorMessage'
import type { TailorState } from './types'

export const TAILOR_ERRORS: StatusMessages = {
  404: 'This job no longer exists.',
  502: "Claude didn't answer. Try again.",
}

export const STREAM_ENDED_EARLY = 'The connection closed before every bullet arrived.'

export const BUTTON_LABELS: Record<TailorState['status'], string> = {
  idle: 'Tailor my bullets',
  tailoring: 'Tailoring…',
  done: 'Tailor my bullets',
  failed: 'Tailor my bullets',
}

export const FLAG_LABELS: Record<Flag['kind'], string> = {
  new_number: 'New number',
  unknown_skill: 'Unknown skill',
  borrowed_skill: 'Skill from the job post',
  unsupported_claim: 'Unsupported claim',
  unverified: 'Not checked',
}

export const FLAG_TONES: Record<Flag['kind'], StatusTone> = {
  new_number: 'danger',
  unknown_skill: 'danger',
  borrowed_skill: 'warning',
  unsupported_claim: 'warning',
  unverified: 'neutral',
}

export const DIFF_MARKS: Record<DiffSegment['op'], MarkKind> = {
  keep: 'kept',
  add: 'added',
  remove: 'removed',
}

export const COPY_LABELS: Record<CopyStatus, string> = {
  idle: 'Copy',
  copied: 'Copied',
  failed: 'Copy failed',
}
