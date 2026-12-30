export interface SseMessage {
  event: string
  data: string
}

interface SplitResult {
  messages: SseMessage[]
  rest: string
}

function toMessage(block: string): SseMessage {
  let event = 'message'
  const data: string[] = []
  for (const line of block.split('\n')) {
    if (line.startsWith('event:')) event = line.slice('event:'.length).trim()
    if (line.startsWith('data:')) data.push(line.slice('data:'.length).trimStart())
  }
  return { event, data: data.join('\n') }
}

export function splitSse(buffer: string): SplitResult {
  const blocks = buffer.replace(/\r\n/g, '\n').split('\n\n')
  const rest = blocks.pop() ?? ''
  return { messages: blocks.filter((block) => block.trim() !== '').map(toMessage), rest }
}
