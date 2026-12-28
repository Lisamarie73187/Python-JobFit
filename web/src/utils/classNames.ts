/** Join class names, skipping empty ones: classNames('a', false, 'b') → 'a b'. */
export function classNames(...names: (string | false | undefined)[]): string {
  return names.filter(Boolean).join(' ')
}
