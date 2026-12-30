import type { ReactNode } from 'react'
import type { Align, Justify, Space } from '@/styles/tokens'
import { layoutClassName } from '../layoutClassName'
import '../layout.css'

export interface HorizontalContainerProps {
  children: ReactNode
  gap?: Space
  padding?: Space
  align?: Align
  justify?: Justify
  noWrap?: boolean
}

export function HorizontalContainer({
  children,
  gap = 'md',
  padding,
  align = 'center',
  justify = 'start',
  noWrap = false,
}: HorizontalContainerProps) {
  return (
    <div className={layoutClassName('horizontal', { gap, padding, align, justify, noWrap })}>
      {children}
    </div>
  )
}
