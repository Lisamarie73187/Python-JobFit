import { VerticalContainer } from '../../../../layout/VerticalContainer'
import { Card } from '../../../../surfaces/Card'
import { Skeleton } from '../../../Skeleton'

export function SkeletonCard() {
  return (
    <Card>
      <VerticalContainer gap="sm">
        <Skeleton width="half" height="heading" />
        <Skeleton width="third" />
        <Skeleton />
      </VerticalContainer>
    </Card>
  )
}
