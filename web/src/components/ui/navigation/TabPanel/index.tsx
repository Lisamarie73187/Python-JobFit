import type { ReactNode } from 'react'
import { panelId, tabId } from '../Tabs/tabIds'

export interface TabPanelProps {
  children: ReactNode
  idPrefix: string
  value: string
}

export function TabPanel({ children, idPrefix, value }: TabPanelProps) {
  return (
    <div role="tabpanel" id={panelId(idPrefix, value)} aria-labelledby={tabId(idPrefix, value)}>
      {children}
    </div>
  )
}
