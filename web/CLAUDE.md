# jobfit web

The React front end: Vite + React + TypeScript, talking to the FastAPI backend in the repo root.
The root `CLAUDE.md` rules (working style, safety, git) apply here too, with one change:
Claude writes the React code in `web/` (I asked for that). Still work one step at a time and
explain each step before editing.

## Structure

```
src/
  api/                   generated schema.ts, the typed client and the TanStack Query client.
                         Never edit schema.ts by hand.
  pages/                 one file per screen. Only picks which component to render.
  components/
    ui/                  reusable primitives, exported from ui/index.ts
      layout/            VerticalContainer, HorizontalContainer
      buttons/           button components
      inputs/            form fields
      text/              headings and other text
    JobList/             every component gets its own folder
      index.tsx
      JobList.css
      useJobList.ts      hook used only by this component
      constants.ts
      types.ts
      JobSkeleton/       subcomponent used only by this component
        index.tsx
  hooks/                 shared hooks
  services/              API calls through the typed client
  styles/                tokens.css and global styles
  utils/                 pure functions
  types/                 shared types
```

## API types
- The pydantic models in `app/models.py` are the source of truth. Never hand-write API types.
- After changing a model or route, run `npm run gen:api` here. It exports `openapi.json` from
  FastAPI (no server needed) and regenerates `src/api/schema.ts`. Commit both: the deployed
  build has no Python, so it needs the generated file.
- `package.json` overrides openapi-typescript's TypeScript peer (it asks for 5, we use 6).
  Remove the override once openapi-typescript supports TypeScript 6.

## Values that must match
- The dev server runs on port 5180 (`vite.config.ts`, with `strictPort`). `CORS_ORIGINS` in
  `app/config.py` allows only that origin.
- The `@/` alias (meaning `src/`) is set in both `vite.config.ts` and `tsconfig.app.json`.
- `MAX_POST_CHARS` in `components/Workspace/ParseJobForm/constants.ts` matches `app/models.py`. The
  form counts like Python does: trimmed text, by code point (`codePointLength`), not `.length`.
- `VITE_API_URL` in `web/.env.local` points the app at another API. Default:
  `http://127.0.0.1:8000`.

## Styling
- Every design value is a CSS custom property in `src/styles/tokens.css`: colors, spacing,
  font sizes and weights, radii, shadows.
- Component CSS uses tokens only, like `var(--space-md)`. No raw colors, px sizes or font sizes
  outside `tokens.css`. No inline `style` props.
- UI primitives take token names as typed props, like `gap="md"` with
  `type Space = "xs" | "sm" | "md" | "lg" | "xl"`, and map them to tokens.

## UI primitives
- Only `components/ui/` renders raw HTML elements like `div` and `span`.
- Feature components build from primitives: `VerticalContainer`, `HorizontalContainer`, text,
  buttons, inputs. If a feature needs an element with no primitive yet, add the primitive.

## Components
- Destructure props in the signature. Name the props interface `<Component>Props` and declare
  it above the component.
- No spread props (`{...props}`). Pass each prop by name.
- Exception: a feature component (not a `components/ui/` primitive) may take one data object,
  like `job` or `suggestion`, instead of one prop per field. Pass the object itself, never
  spread it. Extra values that are not part of the object stay separate named props.
- Components handle rendering only. No fetching, data shaping, or business rules. If there's
  more than a few lines of logic before the `return`, move it into a hook.
- Short inline event handlers that only pass a value along are fine. Put anything with logic
  above the `return`.
- Keep JSX to simple expressions, with no logic inside it.
- Never pass React nodes as props, like `drawer={<Body />}`. `children` is only for wrapping
  content. For different layouts, make different components.
- A page file only picks which component to render. Split by state into separate components,
  with no branching in the page JSX.
- One job per component. Split at ~100 lines or when it renders more than one distinct section.
- Max 200 lines per file.
- Render every state the hook exposes: loading, error, empty, success. Use early returns.
- List keys are stable ids, never the array index.

## Hooks and logic

Data flows one way: service → hook → component.

| Layer | Lives in | Does | Never |
| --- | --- | --- | --- |
| Service | `services/` | Plain async functions that call the API through the typed client. Typed in and out. | Import React |
| Hook | `hooks/` or co-located `use*.ts` | Wraps services, owns state, loading, errors, and business logic. Returns data already shaped for the UI. | Return JSX |
| Util | `utils/` | Pure functions for calculations and transforms. | Have side effects |
| Component | `components/` | Renders what the hook returns. | Call `fetch` or the API client |

- Server data goes through TanStack Query: `useQuery` to read, `useMutation` to change.
  Query keys live in `hooks/queryKeys.ts`. After a change, invalidate the keys it affects
  instead of passing refresh callbacks between components.
- Hooks return our own `AsyncState` (built with `toAsyncState`), so components never import
  TanStack Query.
- Exception: streamed responses (tailoring over server-sent events) don't fit TanStack Query.
  Their hook keeps its own state with `useReducer` and cancels with an `AbortController`.
- Mutations never retry on their own (`retry: false` in `api/queryClient.ts`): a retried parse
  or tailor is another paid Claude call.
- Render loading and error with `AsyncFallback`. Each feature writes its own empty state.
- One concern per hook. Return an object, not a tuple, when it returns more than two values.
- Data hooks are reusable: no component-specific formatting inside them. Shape for a specific
  screen in a separate hook if needed.
- Compute derived values during render. Don't store them in state, and don't use `useEffect`
  to calculate them. `useEffect` is only for syncing with things outside React.
- Don't add `useMemo` or `useCallback` by default. Use them for a measured performance problem
  or a dependency that must stay stable.
- Keep state as local as possible. Lift it only when two components need it. Past two levels of
  prop drilling, use composition or context.
- Avoid `if`/`else` chains, `switch` statements, and nested ternaries that map a value to a
  result. Use a typed object map instead.

## Comments
- No comments in `web/` code, JSDoc included. Use clear names instead.
- Anything a reader must know that code can't say (a value that must match another file)
  goes in this file, under "Values that must match".

## TypeScript
- `strict` on. No `any`. Prefer `unknown` and narrow it.
- Don't silence type errors with `@ts-ignore`, `as any`, or the non-null `!`. Fix the type.
- `interface` for object shapes and props. `type` for unions and utility types.
