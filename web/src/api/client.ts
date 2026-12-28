import createClient from 'openapi-fetch'
import type { paths } from './schema'

// The FastAPI server. Set VITE_API_URL to use another one (Day 35: the deployed API).
const API_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

/** fetch, typed from the backend's OpenAPI schema: paths, bodies and responses. */
export const client = createClient<paths>({ baseUrl: API_URL })
