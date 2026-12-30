import type { ReactNode } from 'react'
import './Mark.css'

export type MarkKind = 'kept' | 'added' | 'removed'

const TAGS = { kept: 'span', added: 'ins', removed: 'del' } as const satisfies Record<
  MarkKind,
  string
>

export interface MarkProps {
  children: ReactNode
  kind: MarkKind
}

export function Mark({ children, kind }: MarkProps) {
  const Tag = TAGS[kind]
  return <Tag className={`mark mark--${kind}`}>{children}</Tag>
}
