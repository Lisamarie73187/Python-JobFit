import { Icon, type IconName } from '../../icons/Icon'
import './MetaItem.css'

export interface MetaItemProps {
  icon: IconName
  text: string
}

export function MetaItem({ icon, text }: MetaItemProps) {
  return (
    <span className="meta-item">
      <Icon name={icon} size="sm" />
      {text}
    </span>
  )
}
