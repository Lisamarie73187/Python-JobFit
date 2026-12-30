import { Button } from '@/components/ui'
import { useCopyToClipboard } from '@/hooks/useCopyToClipboard'
import { COPY_LABELS } from '../../constants'

export interface CopyButtonProps {
  text: string
}

export function CopyButton({ text }: CopyButtonProps) {
  const { status, copy } = useCopyToClipboard(text)

  return (
    <Button variant="secondary" onClick={copy}>
      {COPY_LABELS[status]}
    </Button>
  )
}
