import type { ReactNode } from 'react'
import type { Space } from '@/styles/tokens'
import './Card.css'

export type CardTone = 'default' | 'tinted'

export interface CardProps {
  children: ReactNode
  padding?: Space
  tone?: CardTone
}

export function Card({ children, padding = 'md', tone = 'default' }: CardProps) {
  return <div className={`card card--${tone} card--pad-${padding}`}>{children}</div>
}
