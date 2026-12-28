import { VerticalContainer } from '../../../layout/VerticalContainer'
import { Skeleton } from '../../Skeleton'

export function LinesSkeleton() {
  return (
    <VerticalContainer gap="sm">
      <Skeleton />
      <Skeleton />
      <Skeleton width="half" />
    </VerticalContainer>
  )
}
