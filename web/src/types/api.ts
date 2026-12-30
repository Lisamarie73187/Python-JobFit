import type { components, paths } from '@/api/schema'

type Schemas = components['schemas']

export type HealthResponse = Schemas['HealthResponse']
export type JobPage = Schemas['JobPage']
export type JobSummary = Schemas['JobSummary']
export type SavedJob = Schemas['SavedJob']
export type SalaryRange = Schemas['SalaryRange']

export type JobListQuery = NonNullable<paths['/jobs']['get']['parameters']['query']>
export type JobSort = NonNullable<JobListQuery['sort']>

export type TailorResult = Schemas['DiffedTailorResult']
export type Suggestion = Schemas['DiffedSuggestion']
export type DiffSegment = Schemas['DiffSegment']
export type Flag = Schemas['Flag']

export type JobMatch = Schemas['JobMatch']
export type RequirementGroup = Schemas['RequirementGroup']
export type RequirementMatch = Schemas['RequirementMatch']
export type TailorStartEvent = Schemas['TailorStartEvent']
export type TailorDoneEvent = Schemas['TailorDoneEvent']
export type ErrorResponse = Schemas['ErrorResponse']
