import type { Align, Justify, Space } from '@/styles/tokens'
import { classNames } from '@/utils/classNames'

export interface LayoutOptions {
  gap: Space
  padding?: Space
  align: Align
  justify: Justify
  noWrap?: boolean
}

export function layoutClassName(
  direction: 'vertical' | 'horizontal',
  { gap, padding, align, justify, noWrap = false }: LayoutOptions,
): string {
  return classNames(
    'layout',
    `layout--${direction}`,
    `layout--gap-${gap}`,
    padding && `layout--pad-${padding}`,
    `layout--align-${align}`,
    `layout--justify-${justify}`,
    noWrap && 'layout--no-wrap',
  )
}
