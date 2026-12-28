import type { ReactNode } from 'react'
import type { StatusTone } from '@/styles/tokens'
import './Badge.css'

export interface BadgeProps {
  children: ReactNode
  tone?: StatusTone
}

/** A small rounded label, like a status or a flag. */
export function Badge({ children, tone = 'neutral' }: BadgeProps) {
  return <span className={`badge badge--${tone}`}>{children}</span>
}
