import { Link, Logo, NavItem, NavMenu, Sidebar, VerticalContainer } from '@/components/ui'
import { routes } from '@/utils/routes'
import { NAV_ITEMS } from './constants'
import { HealthStatus } from './HealthStatus'

export function AppSidebar() {
  return (
    <Sidebar>
      <VerticalContainer gap="lg">
        <Link to={routes.home} variant="plain">
          <Logo name="JobFit" />
        </Link>
        <NavMenu label="Main">
          {NAV_ITEMS.map((item) => (
            <NavItem key={item.to} to={item.to} label={item.label} icon={item.icon} end={item.end} />
          ))}
        </NavMenu>
      </VerticalContainer>
      <HealthStatus />
    </Sidebar>
  )
}
