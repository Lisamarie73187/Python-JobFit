import type { ReactNode } from 'react'
import './NavMenu.css'

export interface NavMenuProps {
  children: ReactNode
  label: string
}

export function NavMenu({ children, label }: NavMenuProps) {
  return (
    <nav aria-label={label}>
      <ul className="nav-menu">{children}</ul>
    </nav>
  )
}
