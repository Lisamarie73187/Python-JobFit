import { useEffect, useState } from 'react'
import { getHealth } from '@/services/health'
import type { HealthResponse } from '@/types/api'
import type { AsyncState } from '@/types/asyncState'
import { errorMessage } from '@/utils/errorMessage'

/** Asks the API whether it's up, once, when the component mounts. */
export function useHealth(): AsyncState<HealthResponse> {
  const [state, setState] = useState<AsyncState<HealthResponse>>({ status: 'loading' })

  useEffect(() => {
    // The API is outside React, so this is a real use for an effect. `ignore` drops the answer
    // if the component unmounts first (React's StrictMode mounts twice in development).
    let ignore = false
    getHealth()
      .then((data) => {
        if (!ignore) setState({ status: 'success', data })
      })
      .catch((error: unknown) => {
        if (!ignore) setState({ status: 'error', message: errorMessage(error) })
      })
    return () => {
      ignore = true
    }
  }, [])

  return state
}
