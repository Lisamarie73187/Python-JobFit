import { createBrowserRouter } from 'react-router'
import { AppLayout } from '@/components/AppLayout'
import { HomePage } from '@/pages/HomePage'
import { JobPage } from '@/pages/JobPage'
import { NotFoundPage } from '@/pages/NotFoundPage'

export const router = createBrowserRouter([
  {
    element: <AppLayout />,
    children: [
      { path: '/', element: <HomePage /> },
      { path: '/jobs/:jobId', element: <JobPage /> },
      { path: '*', element: <NotFoundPage /> },
    ],
  },
])
