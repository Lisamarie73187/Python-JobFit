import { useJobMatch } from '@/hooks/useJobMatch'
import type { RequirementGroup, SavedJob } from '@/types/api'
import { MATCH_ERROR } from './constants'
import type { RequirementGroupView, RequirementRowView, RequirementStatus } from './types'

interface UseJobOverviewResult {
  groups: RequirementGroupView[]
  matchError: string | null
}

function withKeys(
  texts: string[],
  statusOf: (index: number) => RequirementStatus,
): RequirementRowView[] {
  const seen = new Map<string, number>()
  return texts.map((text, index) => {
    const count = (seen.get(text) ?? 0) + 1
    seen.set(text, count)
    return { key: `${text}#${count}`, text, status: statusOf(index) }
  })
}

function toGroup(
  title: string,
  texts: string[],
  group: RequirementGroup | null,
  fallback: RequirementStatus,
): RequirementGroupView {
  if (group === null) {
    return { title, rows: withKeys(texts, () => fallback), matchedLabel: null, missingLabel: null }
  }
  return {
    title,
    rows: withKeys(
      group.items.map((item) => item.requirement),
      (index) => (group.items[index].matched ? 'matched' : 'missing'),
    ),
    matchedLabel: group.items.length > 0 ? `${group.matched} matched` : null,
    missingLabel: group.missing > 0 ? `${group.missing} not matched` : null,
  }
}

export function useJobOverview(job: SavedJob): UseJobOverviewResult {
  const match = useJobMatch(job.id)
  const data = match.status === 'success' ? match.data : null
  const fallback: RequirementStatus = match.status === 'error' ? 'unknown' : 'checking'

  return {
    groups: [
      toGroup('Must-haves', job.must_haves ?? [], data?.must_haves ?? null, fallback),
      toGroup('Nice-to-haves', job.nice_to_haves ?? [], data?.nice_to_haves ?? null, fallback),
    ],
    matchError: match.status === 'error' ? MATCH_ERROR : null,
  }
}
