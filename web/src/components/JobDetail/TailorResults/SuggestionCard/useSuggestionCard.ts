import type { DiffSegment, Flag, Suggestion } from '@/types/api'
import { DIFF_MARKS, FLAG_LABELS, FLAG_TONES } from '../constants'
import type { DiffPart, FlagView } from '../types'

interface UseSuggestionCardResult {
  sourceLabel: string
  diffParts: DiffPart[]
  flags: FlagView[]
}

function toDiffParts(segments: DiffSegment[]): DiffPart[] {
  let offset = 0
  return segments.map((segment, index) => {
    const part = {
      key: `${segment.op}:${offset}`,
      text: index < segments.length - 1 ? `${segment.text} ` : segment.text,
      mark: DIFF_MARKS[segment.op],
    }
    offset += part.text.length
    return part
  })
}

function toFlagView(flag: Flag): FlagView {
  return {
    key: `${flag.kind}:${flag.text}`,
    label: `${FLAG_LABELS[flag.kind]}: ${flag.text}`,
    tone: FLAG_TONES[flag.kind],
  }
}

export function useSuggestionCard(suggestion: Suggestion): UseSuggestionCardResult {
  const { company, title } = suggestion.source_role
  return {
    sourceLabel: `${company} · ${title}`,
    diffParts: toDiffParts(suggestion.diff),
    flags: (suggestion.flags ?? []).map(toFlagView),
  }
}
