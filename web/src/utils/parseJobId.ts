const POSITIVE_INTEGER = /^[1-9]\d*$/

export function parseJobId(raw: string | undefined): number | null {
  if (raw === undefined || !POSITIVE_INTEGER.test(raw)) return null
  const id = Number(raw)
  return Number.isSafeInteger(id) ? id : null
}
