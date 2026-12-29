import type { ReactNode } from 'react'
import { Link as RouterLink } from 'react-router'
import './Link.css'

export type LinkVariant = 'default' | 'plain'

export interface LinkProps {
  children: ReactNode
  to: string
  variant?: LinkVariant
}

export function Link({ children, to, variant = 'default' }: LinkProps) {
  return (
    <RouterLink to={to} className={`link link--${variant}`}>
      {children}
    </RouterLink>
  )
}
