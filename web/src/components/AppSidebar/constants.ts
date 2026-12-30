import type { IconName } from '@/components/ui'
import { routes } from '@/utils/routes'

interface NavEntry {
  to: string
  label: string
  icon: IconName
  end: boolean
}

export const NAV_ITEMS: NavEntry[] = [
  { to: routes.home, label: 'Workspace', icon: 'house', end: true },
  { to: routes.jobs, label: 'Saved Jobs', icon: 'briefcase', end: false },
  { to: routes.resume, label: 'Master Resume', icon: 'file', end: false },
  { to: routes.tailored, label: 'Tailored Resumes', icon: 'layers', end: false },
  { to: routes.settings, label: 'Settings', icon: 'settings', end: false },
]
