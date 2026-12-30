import { routes } from '@/utils/routes'
import { Heading, Link, Page, Text } from '@/components/ui'

export function NotFound() {
  return (
    <Page>
      <Heading level={2}>Page not found</Heading>
      <Text tone="muted">There's nothing at this address.</Text>
      <Link to={routes.jobs}>Back to saved jobs</Link>
    </Page>
  )
}
