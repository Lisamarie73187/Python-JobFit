import type { ReactNode } from 'react'
import './Page.css'

export type PageWidth = 'narrow' | 'full'

export interface PageProps {
  children: ReactNode
  width?: PageWidth
}

export function Page({ children, width = 'narrow' }: PageProps) {
  return <div className={`page page--${width}`}>{children}</div>
}
