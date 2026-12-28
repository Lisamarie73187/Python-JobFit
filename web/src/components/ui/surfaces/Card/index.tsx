import type { ReactNode } from 'react'
import type { Space } from '@/styles/tokens'
import './Card.css'

export interface CardProps {
  children: ReactNode
  padding?: Space
}

export function Card({ children, padding = 'md' }: CardProps) {
  return <div className={`card card--pad-${padding}`}>{children}</div>
}
