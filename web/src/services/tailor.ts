import { client } from '@/api/client'
import type { TailorResult } from '@/types/api'
import { unwrap } from '@/utils/apiError'

export async function tailorJob(jobId: number): Promise<TailorResult> {
  return unwrap(await client.POST('/tailor', { body: { job_id: jobId } }))
}
