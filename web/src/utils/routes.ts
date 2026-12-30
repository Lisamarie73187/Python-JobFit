export const routes = {
  home: '/',
  jobs: '/jobs',
  job: (id: number) => `/jobs/${id}`,
  resume: '/resume',
  tailored: '/tailored',
  settings: '/settings',
} as const
