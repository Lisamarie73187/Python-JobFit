import { client } from '@/api/client'
import type { HealthResponse } from '@/types/api'
import { unwrap } from '@/utils/apiError'

export async function getHealth(): Promise<HealthResponse> {
  return unwrap(await client.GET('/health'))
}
