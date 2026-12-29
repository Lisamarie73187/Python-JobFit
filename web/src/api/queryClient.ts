import { QueryClient } from '@tanstack/react-query'
import { isClientError } from '@/utils/apiError'

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: (failureCount, error) => !isClientError(error) && failureCount < 1,
      networkMode: 'always',
    },
    mutations: { retry: false, networkMode: 'always' },
  },
})
