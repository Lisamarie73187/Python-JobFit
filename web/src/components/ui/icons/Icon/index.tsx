import {
  ArrowRight,
  BriefcaseBusiness,
  CalendarDays,
  ChevronDown,
  CircleAlert,
  CircleCheck,
  CircleDashed,
  ChevronRight,
  FileText,
  House,
  LayoutDashboard,
  Layers,
  MapPin,
  Search,
  Settings,
} from 'lucide-react'
import type { IconSize, IconTone } from '@/styles/tokens'
import './Icon.css'

const ICONS = {
  arrowRight: ArrowRight,
  house: House,
  briefcase: BriefcaseBusiness,
  calendar: CalendarDays,
  chevronDown: ChevronDown,
  circleAlert: CircleAlert,
  circleCheck: CircleCheck,
  circleDashed: CircleDashed,
  chevronRight: ChevronRight,
  dashboard: LayoutDashboard,
  file: FileText,
  layers: Layers,
  mapPin: MapPin,
  search: Search,
  settings: Settings,
} as const

export type IconName = keyof typeof ICONS

export interface IconProps {
  name: IconName
  size?: IconSize
  tone?: IconTone
}

export function Icon({ name, size = 'md', tone = 'inherit' }: IconProps) {
  const Svg = ICONS[name]
  return <Svg className={`icon icon--${size} icon--tone-${tone}`} aria-hidden="true" />
}
