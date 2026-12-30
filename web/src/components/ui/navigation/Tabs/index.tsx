import type { KeyboardEvent } from 'react'
import { panelId, tabId } from './tabIds'
import './Tabs.css'

export interface TabOption<T extends string> {
  value: T
  label: string
}

export interface TabsProps<T extends string> {
  idPrefix: string
  label: string
  tabs: TabOption<T>[]
  value: T
  onChange: (value: T) => void
}

const ARROW_STEPS: Partial<Record<string, number>> = { ArrowRight: 1, ArrowLeft: -1 }

export function Tabs<T extends string>({ idPrefix, label, tabs, value, onChange }: TabsProps<T>) {
  function handleKeyDown(event: KeyboardEvent<HTMLDivElement>): void {
    const step = ARROW_STEPS[event.key]
    if (step === undefined) return
    const current = tabs.findIndex((tab) => tab.value === value)
    const next = tabs[(current + step + tabs.length) % tabs.length]
    onChange(next.value)
    document.getElementById(tabId(idPrefix, next.value))?.focus()
  }

  return (
    <div className="tabs" role="tablist" aria-label={label} onKeyDown={handleKeyDown}>
      {tabs.map((tab) => (
        <button
          key={tab.value}
          id={tabId(idPrefix, tab.value)}
          type="button"
          role="tab"
          className={tab.value === value ? 'tabs__tab tabs__tab--active' : 'tabs__tab'}
          aria-selected={tab.value === value}
          aria-controls={panelId(idPrefix, tab.value)}
          tabIndex={tab.value === value ? 0 : -1}
          onClick={() => onChange(tab.value)}
        >
          {tab.label}
        </button>
      ))}
    </div>
  )
}
