## Examples

Good examples:

> **high — Flat component directory with no organisation**
> `src/components/` contains 40+ components in a single directory with no
> grouping by feature or domain. Related components (e.g. `UserCard`,
> `UserList`, `UserProfile`) sit alongside unrelated ones (`Sidebar`,
> `Toast`, `Modal`). This makes it hard to understand component ownership
> and increases the risk of naming collisions. **Suggestion:** group
> components by feature domain (e.g. `components/users/`, `components/orders/`).
> **Effort:** medium

> **medium — Duplicate auth state across hook and context**
> `src/hooks/useAuth.ts` maintains its own user state via `useState`, while
> `src/context/AuthContext.tsx` provides user state via context. Components
> inconsistently consume one or the other, leading to stale data when only
> one source is updated. **Suggestion:** consolidate into the context
> provider and have the hook consume from context. **Effort:** small

## Checks

### React / Web-specific

- **Component organisation** — are components grouped by feature/domain or
  dumped in a flat directory? Is there a clear distinction between shared
  and feature-specific components?
- **State architecture** — is state management coherent? Are there competing
  state solutions (context + Redux + local state all managing overlapping
  data)? Is state lifted appropriately or over-lifted?
- **Hook design** — are custom hooks focused and reusable, or are they
  monolithic grab-bags? Do hooks have clear input/output contracts?
- **Data fetching patterns** — is there a consistent approach to data
  fetching (React Query, SWR, custom hooks)? Are loading/error states
  handled uniformly?
- **Route structure** — does the routing reflect the information architecture?
  Are there deeply nested or overly flat route structures? Is code-splitting
  aligned with routes?
- **Type safety** — are TypeScript types used effectively across module
  boundaries, or are there `any` escape hatches at integration points?
- **Shared utilities** — are shared helpers, constants, and types organised
  in a discoverable way, or scattered across feature directories?
- **Styling approach** — is there one consistent styling strategy (CSS
  modules, Tailwind, styled-components) or a mix? Are design tokens/theme
  variables used for shared values?
- **Bundle and dependency bloat** — are there unnecessarily large
  dependencies, duplicate libraries serving the same purpose, or imports
  that could be replaced with smaller alternatives?
