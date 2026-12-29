import { useParams } from 'react-router'
import { useJob } from '@/hooks/useJob'
import { parseJobId } from '@/utils/parseJobId'

export function useJobDetail(): ReturnType<typeof useJob> {
  const { jobId } = useParams()
  return useJob(parseJobId(jobId))
}
