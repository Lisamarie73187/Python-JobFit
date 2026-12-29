import { routes } from '@/utils/routes'
import { Outlet } from 'react-router'
import { Heading, Link, Text, VerticalContainer } from '@/components/ui'
import { HealthStatus } from './HealthStatus'

export function AppLayout() {
  return (
    <VerticalContainer gap="md" padding="xl">
      <Heading level={1}>
        <Link to={routes.home} variant="plain">
          JobFit
        </Link>
      </Heading>
      <Text tone="muted">Tailor your real resume bullets to each job, with nothing made up.</Text>
      <HealthStatus />
      <Outlet />
    </VerticalContainer>
  )
}
