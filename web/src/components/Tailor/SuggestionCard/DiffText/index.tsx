import { Mark, Text } from '@/components/ui'
import type { DiffPart } from '../../types'

export interface DiffTextProps {
  parts: DiffPart[]
}

export function DiffText({ parts }: DiffTextProps) {
  return (
    <Text>
      {parts.map((part) => (
        <Mark key={part.key} kind={part.mark}>
          {part.text}
        </Mark>
      ))}
    </Text>
  )
}
