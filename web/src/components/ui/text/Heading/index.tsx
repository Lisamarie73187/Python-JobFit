import type { ReactNode } from 'react'
import '../text.css'

type HeadingLevel = 1 | 2 | 3

const TAGS = { 1: 'h1', 2: 'h2', 3: 'h3' } as const satisfies Record<HeadingLevel, string>

export interface HeadingProps {
  children: ReactNode
  level: HeadingLevel
}

export function Heading({ children, level }: HeadingProps) {
  const Tag = TAGS[level]
  return <Tag className={`heading heading--${level}`}>{children}</Tag>
}
