import type { JobSummary } from '@/types/api'
import { formatDate } from '@/utils/formatDate'
import { formatSalary } from '@/utils/formatSalary'

interface JobMetaView {
  subtitle: string
  salary: string | null
  savedOn: string
}

export function useJobMeta(job: JobSummary): JobMetaView {
  return {
    subtitle: [job.company, job.location].filter(Boolean).join(' · '),
    salary: formatSalary(job.salary),
    savedOn: `Saved ${formatDate(job.created_at)}`,
  }
}
