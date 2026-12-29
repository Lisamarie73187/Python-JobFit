import type { ReactNode } from 'react'
import type { FontSize, FontWeight, TextTone } from '@/styles/tokens'
import { classNames } from '@/utils/classNames'
import '../text.css'

export interface TextProps {
  children: ReactNode
  size?: FontSize
  weight?: FontWeight
  tone?: TextTone
  preserveLines?: boolean
}

export function Text({
  children,
  size = 'md',
  weight = 'regular',
  tone = 'default',
  preserveLines = false,
}: TextProps) {
  const className = classNames(
    'text',
    `text--size-${size}`,
    `text--weight-${weight}`,
    `text--tone-${tone}`,
    preserveLines && 'text--preserve-lines',
  )
  return <p className={className}>{children}</p>
}
