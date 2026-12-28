import type { ReactNode } from 'react'

export interface LiveRegionProps {
  children: ReactNode
}

export function LiveRegion({ children }: LiveRegionProps) {
  return <div role="status">{children}</div>
}
