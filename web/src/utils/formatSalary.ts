import type { SalaryRange } from '@/types/api'

const dollars = new Intl.NumberFormat('en-US', {
  style: 'currency',
  currency: 'USD',
  notation: 'compact',
  minimumFractionDigits: 0,
  maximumFractionDigits: 1,
})

export function formatSalary(salary: SalaryRange | null | undefined): string | null {
  const min = salary?.min ?? null
  const max = salary?.max ?? null

  if (min !== null && max !== null) {
    return min === max ? dollars.format(min) : `${dollars.format(min)}–${dollars.format(max)}`
  }
  if (min !== null) return `From ${dollars.format(min)}`
  if (max !== null) return `Up to ${dollars.format(max)}`
  return null
}
