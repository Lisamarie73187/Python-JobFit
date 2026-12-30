import type { AvatarSize, AvatarTone } from '@/styles/tokens'
import './Avatar.css'

export interface AvatarProps {
  letter: string
  tone?: AvatarTone
  size?: AvatarSize
}

export function Avatar({ letter, tone = 'teal', size = 'md' }: AvatarProps) {
  return (
    <div className={`avatar avatar--${tone} avatar--${size}`} aria-hidden="true">
      {letter}
    </div>
  )
}
