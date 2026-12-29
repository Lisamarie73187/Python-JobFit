export const routes = {
  home: '/',
  job: (id: number) => `/jobs/${id}`,
} as const
