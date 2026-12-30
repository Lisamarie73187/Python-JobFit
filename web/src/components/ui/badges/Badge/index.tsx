import type { ReactNode } from 'react'
import type { StatusTone } from '@/styles/tokens'
import { Icon, type IconName } from '../../icons/Icon'
import './Badge.css'

export interface BadgeProps {
  children: ReactNode
  tone?: StatusTone
  icon?: IconName
}

export function Badge({ children, tone = 'neutral', icon }: BadgeProps) {
  return (
    <span className={`badge badge--${tone}`}>
      {icon && <Icon name={icon} size="sm" />}
      {children}
    </span>
  )
}
