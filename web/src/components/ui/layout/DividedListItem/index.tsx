import type { ReactNode } from 'react'

export interface DividedListItemProps {
  children: ReactNode
}

export function DividedListItem({ children }: DividedListItemProps) {
  return <li className="divided-list__item">{children}</li>
}

export function Grow({ children }: DividedListItemProps) {
  return <div className="divided-list__grow">{children}</div>
}
