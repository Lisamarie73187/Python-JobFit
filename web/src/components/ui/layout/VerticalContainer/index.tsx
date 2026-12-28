import type { ReactNode } from 'react'
import type { Align, Justify, Space } from '@/styles/tokens'
import { layoutClassName } from '../layoutClassName'
import '../layout.css'

export interface VerticalContainerProps {
  children: ReactNode
  gap?: Space
  padding?: Space
  align?: Align
  justify?: Justify
}

/** Stacks its children top to bottom. */
export function VerticalContainer({
  children,
  gap = 'md',
  padding,
  align = 'stretch',
  justify = 'start',
}: VerticalContainerProps) {
  return (
    <div className={layoutClassName('vertical', { gap, padding, align, justify })}>{children}</div>
  )
}
