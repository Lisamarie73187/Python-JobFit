import type { AvatarTone } from '@/styles/tokens'
import type { SavedJob } from '@/types/api'
import { formatDate } from '@/utils/formatDate'
import { formatSalary } from '@/utils/formatSalary'

const AVATAR_TONES: AvatarTone[] = ['teal', 'yellow']

interface JobHeaderView {
  letter: string
  avatarTone: AvatarTone
  place: string | null
  salary: string | null
  savedOn: string
}

export function useJobHeader(job: SavedJob): JobHeaderView {
  const place = [job.location, job.remote ? 'Remote' : null].filter(Boolean).join(' · ')
  return {
    letter: job.company.trim().charAt(0).toUpperCase() || '?',
    avatarTone: AVATAR_TONES[job.id % AVATAR_TONES.length],
    place: place || null,
    salary: formatSalary(job.salary),
    savedOn: `Saved ${formatDate(job.created_at)}`,
  }
}
