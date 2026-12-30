import type { IconName } from '@/components/ui'
import type { IconTone, StatusTone } from '@/styles/tokens'
import type { RequirementStatus } from './types'

interface StatusLook {
  icon: IconName
  iconTone: IconTone
  badgeTone: StatusTone
  label: string
}

export const STATUS_LOOKS: Record<RequirementStatus, StatusLook> = {
  matched: { icon: 'circleCheck', iconTone: 'success', badgeTone: 'success', label: 'Matched' },
  missing: { icon: 'circleAlert', iconTone: 'warning', badgeTone: 'warning', label: 'Not matched' },
  checking: { icon: 'circleDashed', iconTone: 'muted', badgeTone: 'neutral', label: 'Checking…' },
  unknown: { icon: 'circleDashed', iconTone: 'muted', badgeTone: 'neutral', label: 'Unknown' },
}

export const MATCH_ERROR = "Couldn't check your profile against this job."
