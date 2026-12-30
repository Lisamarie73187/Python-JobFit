import { Outlet } from 'react-router'
import { Heading, SplitView, Text, VerticalContainer } from '@/components/ui'
import { JobList } from './JobList'

export function SavedJobs() {
  return (
    <SplitView>
      <VerticalContainer gap="lg">
        <VerticalContainer gap="xs">
          <Heading level={1}>Saved jobs</Heading>
          <Text tone="muted">Your saved opportunities and analysis.</Text>
        </VerticalContainer>
        <JobList />
      </VerticalContainer>
      <Outlet />
    </SplitView>
  )
}
