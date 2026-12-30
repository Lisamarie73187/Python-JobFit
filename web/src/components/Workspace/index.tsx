import { Page, PageHeader } from '@/components/ui'
import { ParseJobForm } from './ParseJobForm'

export function Workspace() {
  return (
    <Page>
      <PageHeader
        icon="dashboard"
        title="Your workspace"
        subtitle="A smarter way to tailor your resume."
      />
      <ParseJobForm />
    </Page>
  )
}
