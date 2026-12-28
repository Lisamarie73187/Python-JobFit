import { VerticalContainer } from '../../../layout/VerticalContainer'
import { SkeletonCard } from './SkeletonCard'

export function CardsSkeleton() {
  return (
    <VerticalContainer gap="md">
      <SkeletonCard />
      <SkeletonCard />
      <SkeletonCard />
    </VerticalContainer>
  )
}
