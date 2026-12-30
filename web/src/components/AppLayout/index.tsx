import { Outlet } from 'react-router'
import { AppSidebar } from '@/components/AppSidebar'
import { AppShell, MainContent } from '@/components/ui'

export function AppLayout() {
  return (
    <AppShell>
      <AppSidebar />
      <MainContent>
        <Outlet />
      </MainContent>
    </AppShell>
  )
}
