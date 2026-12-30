export function tabId(idPrefix: string, value: string): string {
  return `${idPrefix}-tab-${value}`
}

export function panelId(idPrefix: string, value: string): string {
  return `${idPrefix}-panel-${value}`
}
