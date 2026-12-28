import type { ReactNode } from 'react'

export interface ListItemProps {
  children: ReactNode
}

export function ListItem({ children }: ListItemProps) {
  return <li>{children}</li>
}
