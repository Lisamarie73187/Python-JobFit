import createClient from 'openapi-fetch'
import type { paths } from './schema'

const API_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

export const client = createClient<paths>({ baseUrl: API_URL })
