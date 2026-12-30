import type { ReactNode } from 'react'
import './Panel.css'

export interface PanelProps {
  children: ReactNode
}

export interface PanelHeaderProps {
  children: ReactNode
}

export function Panel({ children }: PanelProps) {
  return <section className="panel">{children}</section>
}

export function PanelHeader({ children }: PanelHeaderProps) {
  return <div className="panel__header">{children}</div>
}

export function PanelBody({ children }: PanelProps) {
  return <div className="panel__body">{children}</div>
}
