export type RequirementStatus = 'matched' | 'missing' | 'checking' | 'unknown'

export interface RequirementRowView {
  key: string
  text: string
  status: RequirementStatus
}

export interface RequirementGroupView {
  title: string
  rows: RequirementRowView[]
  matchedLabel: string | null
  missingLabel: string | null
}
