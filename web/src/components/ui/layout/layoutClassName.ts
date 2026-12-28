import type { Align, Justify, Space } from '@/styles/tokens'
import { classNames } from '@/utils/classNames'

export interface LayoutOptions {
  gap: Space
  padding?: Space
  align: Align
  justify: Justify
}

/** The CSS classes from layout.css for a vertical or horizontal container. */
export function layoutClassName(
  direction: 'vertical' | 'horizontal',
  { gap, padding, align, justify }: LayoutOptions,
): string {
  return classNames(
    'layout',
    `layout--${direction}`,
    `layout--gap-${gap}`,
    padding && `layout--pad-${padding}`,
    `layout--align-${align}`,
    `layout--justify-${justify}`,
  )
}
