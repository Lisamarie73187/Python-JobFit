import type { IconName } from '../../icons/Icon'
import { IconTile } from '../../surfaces/IconTile'
import { Heading } from '../../text/Heading'
import { Text } from '../../text/Text'
import { Divider } from '../Divider'
import './PageHeader.css'

export interface PageHeaderProps {
  title: string
  subtitle: string
  icon: IconName
}

export function PageHeader({ title, subtitle, icon }: PageHeaderProps) {
  return (
    <header className="page-header">
      <div className="page-header__row">
        <IconTile icon={icon} />
        <div className="page-header__text">
          <Heading level={1}>{title}</Heading>
          <Text size="lg" tone="muted">
            {subtitle}
          </Text>
        </div>
      </div>
      <Divider />
    </header>
  )
}
