import type { ReactNode } from 'react'
import './Sidebar.css'

export interface SidebarProps {
  children: ReactNode
}

export function Sidebar({ children }: SidebarProps) {
  return <aside className="sidebar">{children}</aside>
}
