import { NavLink } from 'react-router'
import { Icon, type IconName } from '../../icons/Icon'
import './NavItem.css'

export interface NavItemProps {
  to: string
  label: string
  icon: IconName
  end?: boolean
}

function navItemClassName({ isActive }: { isActive: boolean }): string {
  return isActive ? 'nav-item nav-item--active' : 'nav-item'
}

export function NavItem({ to, label, icon, end = false }: NavItemProps) {
  return (
    <li>
      <NavLink to={to} end={end} className={navItemClassName}>
        <Icon name={icon} />
        <span>{label}</span>
      </NavLink>
    </li>
  )
}
