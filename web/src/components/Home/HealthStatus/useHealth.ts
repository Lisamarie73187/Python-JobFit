import { useEffect, useState } from 'react'
import { getHealth } from '@/services/health'
import type { HealthResponse } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { errorMessage } from '@/utils/errorMessage'

export function useHealth(): AsyncState<HealthResponse> {
  const [state, setState] = useState<AsyncState<HealthResponse>>({ status: 'loading' })

  useEffect(() => {
    let ignore = false
    getHealth().then(
      (data) => {
        if (!ignore) setState({ status: 'success', data })
      },
      (error: unknown) => {
        if (!ignore) setState({ status: 'error', message: errorMessage(error) })
      },
    )
    return () => {
      ignore = true
    }
  }, [])

  return state
}
