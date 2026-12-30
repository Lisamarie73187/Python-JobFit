import type { ReactNode } from 'react'
import { NavLink } from 'react-router'
import './CardLink.css'

export interface CardLinkProps {
  children: ReactNode
  to: string
}

function cardLinkClassName({ isActive }: { isActive: boolean }): string {
  return isActive ? 'card-link card-link--active' : 'card-link'
}

export function CardLink({ children, to }: CardLinkProps) {
  return (
    <NavLink to={to} className={cardLinkClassName}>
      {children}
    </NavLink>
  )
}
