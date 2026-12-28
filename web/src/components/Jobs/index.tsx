import { Heading, VerticalContainer } from '@/components/ui'
import { JobList } from './JobList'
import { ParseJobForm } from './ParseJobForm'

export function Jobs() {
  return (
    <VerticalContainer gap="xl">
      <ParseJobForm />
      <VerticalContainer gap="md">
        <Heading level={2}>Saved jobs</Heading>
        <JobList />
      </VerticalContainer>
    </VerticalContainer>
  )
}
