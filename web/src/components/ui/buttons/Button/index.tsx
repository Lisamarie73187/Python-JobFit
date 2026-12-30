import type { ReactNode } from 'react'
import { Icon, type IconName } from '../../icons/Icon'
import './Button.css'

export type ButtonVariant = 'primary' | 'secondary'

export interface ButtonProps {
  children: ReactNode
  onClick?: () => void
  type?: 'button' | 'submit'
  variant?: ButtonVariant
  disabled?: boolean
  iconAfter?: IconName
}

export function Button({
  children,
  onClick,
  type = 'button',
  variant = 'primary',
  disabled = false,
  iconAfter,
}: ButtonProps) {
  return (
    <button type={type} className={`button button--${variant}`} onClick={onClick} disabled={disabled}>
      {children}
      {iconAfter && <Icon name={iconAfter} size="sm" />}
    </button>
  )
}
