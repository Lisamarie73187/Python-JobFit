import { Card, type IconName, Page, PageHeader, Text } from '@/components/ui'

export interface ComingSoonProps {
  title: string
  icon: IconName
}

export function ComingSoon({ title, icon }: ComingSoonProps) {
  return (
    <Page>
      <PageHeader icon={icon} title={title} subtitle="Coming soon." />
      <Card padding="lg">
        <Text tone="muted">This page isn't built yet.</Text>
      </Card>
    </Page>
  )
}
