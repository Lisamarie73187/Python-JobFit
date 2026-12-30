import { createBrowserRouter } from 'react-router'
import { AppLayout } from '@/components/AppLayout'
import { JobPage } from '@/pages/JobPage'
import { NoJobSelectedPage } from '@/pages/NoJobSelectedPage'
import { NotFoundPage } from '@/pages/NotFoundPage'
import { ResumePage } from '@/pages/ResumePage'
import { SavedJobsPage } from '@/pages/SavedJobsPage'
import { SettingsPage } from '@/pages/SettingsPage'
import { TailoredPage } from '@/pages/TailoredPage'
import { WorkspacePage } from '@/pages/WorkspacePage'
import { routes } from '@/utils/routes'

export const router = createBrowserRouter([
  {
    element: <AppLayout />,
    children: [
      { path: routes.home, element: <WorkspacePage /> },
      {
        path: routes.jobs,
        element: <SavedJobsPage />,
        children: [
          { index: true, element: <NoJobSelectedPage /> },
          { path: ':jobId', element: <JobPage /> },
        ],
      },
      { path: routes.resume, element: <ResumePage /> },
      { path: routes.tailored, element: <TailoredPage /> },
      { path: routes.settings, element: <SettingsPage /> },
      { path: '*', element: <NotFoundPage /> },
    ],
  },
])
