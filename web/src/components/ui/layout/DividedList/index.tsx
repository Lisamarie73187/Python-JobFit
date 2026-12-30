import type { ReactNode } from 'react'
import './DividedList.css'

export interface DividedListProps {
  children: ReactNode
}

export function DividedList({ children }: DividedListProps) {
  return <ul className="divided-list">{children}</ul>
}
