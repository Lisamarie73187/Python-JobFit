import type { ReactNode } from 'react'
import './MainContent.css'

export interface MainContentProps {
  children: ReactNode
}

export function MainContent({ children }: MainContentProps) {
  return (
    <main className="main-content">{children}</main>
  )
}
