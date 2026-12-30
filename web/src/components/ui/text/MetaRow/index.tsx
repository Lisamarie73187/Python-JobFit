import type { ReactNode } from 'react'
import './MetaRow.css'

export interface MetaRowProps {
  children: ReactNode
}

export function MetaRow({ children }: MetaRowProps) {
  return <div className="meta-row">{children}</div>
}
