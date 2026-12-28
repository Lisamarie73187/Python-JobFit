import './Skeleton.css'

export type SkeletonWidth = 'full' | 'half' | 'third'
export type SkeletonHeight = 'text' | 'heading' | 'block'

export interface SkeletonProps {
  width?: SkeletonWidth
  height?: SkeletonHeight
}

export function Skeleton({ width = 'full', height = 'text' }: SkeletonProps) {
  return (
    <span
      className={`skeleton skeleton--width-${width} skeleton--height-${height}`}
      aria-hidden="true"
    />
  )
}
