import type { ReactNode } from 'react'
import type { FontSize, FontWeight, TextTone } from '@/styles/tokens'
import { classNames } from '@/utils/classNames'
import '../text.css'

export interface TextProps {
  children: ReactNode
  size?: FontSize
  weight?: FontWeight
  tone?: TextTone
}

/** A paragraph of text, styled only through tokens. */
export function Text({ children, size = 'md', weight = 'regular', tone = 'default' }: TextProps) {
  const className = classNames(
    'text',
    `text--size-${size}`,
    `text--weight-${weight}`,
    `text--tone-${tone}`,
  )
  return <p className={className}>{children}</p>
}
