import { client } from '@/api/client'
import type { HealthResponse } from '@/types/api'

export async function getHealth(): Promise<HealthResponse> {
  const { data } = await client.GET('/health')
  if (!data) throw new Error('The API answered with an error.')
  return data
}
