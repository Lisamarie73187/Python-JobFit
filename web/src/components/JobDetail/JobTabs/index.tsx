import { TabPanel, Tabs, VerticalContainer } from '@/components/ui'
import type { SavedJob } from '@/types/api'
import { JOB_PANELS, JOB_TABS } from './constants'
import { useJobTabs } from './useJobTabs'

export interface JobTabsProps {
  job: SavedJob
}

export function JobTabs({ job }: JobTabsProps) {
  const { tab, setTab } = useJobTabs()
  const Panel = JOB_PANELS[tab]

  return (
    <VerticalContainer gap="lg">
      <Tabs idPrefix="job" label="Job sections" tabs={JOB_TABS} value={tab} onChange={setTab} />
      <TabPanel idPrefix="job" value={tab}>
        <Panel job={job} />
      </TabPanel>
    </VerticalContainer>
  )
}
