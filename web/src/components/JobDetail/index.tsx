import { Link, VerticalContainer } from '@/components/ui'
import { routes } from '@/utils/routes'
import { JobDetailContent } from './JobDetailContent'
import { useJobDetail } from './useJobDetail'

export function JobDetail() {
  const { state, retry } = useJobDetail()

  return (
    <VerticalContainer gap="lg">
      <Link to={routes.home}>← All jobs</Link>
      <JobDetailContent state={state} onRetry={retry} />
    </VerticalContainer>
  )
}
