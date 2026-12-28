import type { ReactNode } from 'react'
import type { Space } from '@/styles/tokens'
import { classNames } from '@/utils/classNames'
import { layoutClassName } from '../layoutClassName'
import '../layout.css'
import './List.css'

export interface ListProps {
  children: ReactNode
  gap?: Space
}

export function List({ children, gap = 'md' }: ListProps) {
  const className = classNames(
    'list',
    layoutClassName('vertical', { gap, align: 'stretch', justify: 'start' }),
  )
  return <ul className={className}>{children}</ul>
}
