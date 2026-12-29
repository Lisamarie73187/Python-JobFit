import { client } from '@/api/client'
import type { JobListQuery, JobPage, SavedJob } from '@/types/api'
import { unwrap } from '@/utils/apiError'

export async function listJobs(query: JobListQuery = {}): Promise<JobPage> {
  return unwrap(await client.GET('/jobs', { params: { query } }))
}

export async function parseJob(text: string): Promise<SavedJob> {
  return unwrap(await client.POST('/parse', { body: { text } }))
}

export async function getJob(id: number): Promise<SavedJob> {
  return unwrap(await client.GET('/jobs/{job_id}', { params: { path: { job_id: id } } }))
}
