## Examples

Good examples:

> **quality-of-life — Keyboard shortcuts for frequent actions**
> The app requires mouse clicks for all interactions. Adding keyboard
> shortcuts (e.g. `Cmd+K` for search, `Cmd+N` for new item) would
> significantly speed up workflows for regular users.
> **Builds on:** existing action handlers in each component.
> **Effort:** medium

> **table-stakes — Persistent filter state via URL params**
> Filter selections in `src/components/FilterBar.tsx` are stored in local
> state and lost on page refresh or when sharing links. Syncing filters to
> URL search params would make filtered views shareable and bookmarkable.
> **Builds on:** existing React Router setup in `src/App.tsx`.
> **Effort:** small

## Checks

### React / Web-specific

- **URL-driven state** — can key application state (filters, search terms,
  selected tabs, pagination) be shared via URL? Are deep links supported?
- **Offline and resilience** — does the app handle network failures
  gracefully? Is there any offline capability or optimistic UI?
- **Real-time updates** — would any data benefit from live updates instead
  of manual refresh? Are there collaboration scenarios?
- **Keyboard shortcuts and command palette** — can power users navigate and
  act without the mouse? Is there a discoverable command interface?
- **Progressive enhancement** — does the app work with JavaScript loading
  delays? Are critical paths server-rendered or statically generated?
- **Bulk operations** — can users act on multiple items at once (select all,
  bulk delete, bulk edit)?
- **Data export** — can users get their data out (CSV, JSON, PDF)?
- **Notifications** — are users informed of background events, completed
  actions, or items needing attention?
- **Sharing and collaboration** — can users share views, results, or
  content with others?
