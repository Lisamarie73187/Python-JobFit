import { routes } from '@/utils/routes'
import { Heading, Link, Text, VerticalContainer } from '@/components/ui'

export function NotFound() {
  return (
    <VerticalContainer gap="sm">
      <Heading level={2}>Page not found</Heading>
      <Text tone="muted">There's nothing at this address.</Text>
      <Link to={routes.home}>Back to your jobs</Link>
    </VerticalContainer>
  )
}
