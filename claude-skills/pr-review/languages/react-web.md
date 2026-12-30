## Examples

Good examples:

> `src/hooks/useAuth.ts:L42` — This now calls `getUser()` without awaiting,
> but `getUser` is async and the return value is used on L44. This will
> silently resolve to a Promise object. **Fix:** add `await`.

> `src/components/UserCard.tsx:L18` — The `onClick` handler captures
> `userId` from the closure but `userId` can change between renders because
> it comes from props. **Fix:** either move the handler inside the effect or
> use a ref to hold the latest value.

## Checks

### React / Web-specific

- **TypeScript** — unsafe casts (`as any`), missing or overly broad types,
  ignoring the return type of narrowing checks
- **React patterns**
  - Rules of Hooks violations (conditional hooks, hooks inside loops)
  - Missing or incorrect dependency arrays on `useEffect`, `useMemo`, `useCallback`
  - Unnecessary re-renders (new object/array/function refs created each render)
  - Missing `key` props or keys derived from array index when list order can change
  - State that should be derived rather than synced
- **Accessibility (a11y)**
  - Interactive elements missing accessible names or roles
  - Missing keyboard handling for custom interactive components
  - Images without meaningful `alt` text (or missing `alt=""` for decorative images)
  - Improper heading hierarchy or semantic HTML issues
  - Focus management after route transitions or modal open/close
- **Styling & layout**
  - Hardcoded values that should use design tokens or theme variables
  - Missing responsive handling or broken layout at common breakpoints
  - Z-index conflicts or values introduced without clear layering rationale
- **Performance**
  - Large or synchronous imports that could be lazy-loaded
  - Expensive computation or filtering inside render without memoisation
  - Event handlers or subscriptions not cleaned up on unmount
  - Unnecessary network requests (duplicate fetches, missing deduplication)
- **UX completeness**
  - Missing loading, error, or empty states for data-dependent UI
  - Optimistic updates without rollback on failure
  - Form submissions without disabled-while-pending or feedback
