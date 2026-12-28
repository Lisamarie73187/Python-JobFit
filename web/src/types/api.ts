import type { components } from '@/api/schema'

// Short names for the generated API types. Add one here when a new model is needed.
type Schemas = components['schemas']

export type HealthResponse = Schemas['HealthResponse']
