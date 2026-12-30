import { Icon, type IconName } from '../../icons/Icon'
import './IconTile.css'

export interface IconTileProps {
  icon: IconName
}

export function IconTile({ icon }: IconTileProps) {
  return (
    <div className="icon-tile">
      <Icon name={icon} size="lg" />
    </div>
  )
}
