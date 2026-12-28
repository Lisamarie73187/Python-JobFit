import type { JobSummary } from '@/types/api'
import { formatDate } from '@/utils/formatDate'
import { formatSalary } from '@/utils/formatSalary'

interface JobCardView {
  subtitle: string
  salary: string | null
  savedOn: string
}

export function useJobCard(job: JobSummary): JobCardView {
  return {
    subtitle: [job.company, job.location].filter(Boolean).join(' · '),
    salary: formatSalary(job.salary),
    savedOn: `Saved ${formatDate(job.created_at)}`,
  }
}
