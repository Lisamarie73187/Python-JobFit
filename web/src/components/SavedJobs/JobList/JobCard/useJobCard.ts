import type { AvatarTone } from '@/styles/tokens'
import type { JobSummary } from '@/types/api'
import { formatSalary } from '@/utils/formatSalary'
import { routes } from '@/utils/routes'

const AVATAR_TONES: AvatarTone[] = ['teal', 'yellow']

interface JobCardView {
  to: string
  letter: string
  avatarTone: AvatarTone
  salary: string | null
}

export function useJobCard(job: JobSummary): JobCardView {
  return {
    to: routes.job(job.id),
    letter: job.company.trim().charAt(0).toUpperCase() || '?',
    avatarTone: AVATAR_TONES[job.id % AVATAR_TONES.length],
    salary: formatSalary(job.salary),
  }
}
