import { Disclosure, Text } from '@/components/ui'

export interface OriginalPostProps {
  text: string
}

export function OriginalPost({ text }: OriginalPostProps) {
  return (
    <Disclosure summary="Show original post">
      <Text size="sm" preserveLines>
        {text}
      </Text>
    </Disclosure>
  )
}
