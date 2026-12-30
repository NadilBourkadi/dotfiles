## Examples

Good examples:

> **medium — Inconsistent card components across pages**
> `src/components/ProjectCard.tsx` and `src/components/TeamCard.tsx` display
> similar data (title, description, metadata) but use different layouts,
> spacing, and hover effects. The Projects page uses rounded corners with
> shadows while the Teams page uses flat bordered cards. This creates a
> disjointed feel. **Suggestion:** consolidate into a shared `Card` component
> with consistent styling.

> **high — Unnecessary confirmation modal on non-destructive action**
> Clicking "Save Draft" in `src/components/Editor.tsx` triggers a
> confirmation dialog ("Are you sure?") even though saving a draft is
> non-destructive and easily reversible. This adds friction to the most
> common action. **Suggestion:** remove the confirmation and provide an
> undo toast instead. Reserve modals for destructive or irreversible actions.

## Checks

### React / Web-specific

- **Component consistency** — are visually similar components using a shared
  implementation, or are there one-off variants that diverge in styling and
  behaviour?
- **Design token usage** — are colours, spacing, font sizes, and border
  radii coming from a consistent set of tokens or theme, or are there
  hardcoded values that drift?
- **Responsive implementation** — does the layout adapt to common
  breakpoints? Are there screens that break or feel cramped on smaller
  viewports?
- **Loading patterns** — are loading states consistent (all spinners, all
  skeletons, or a clear rationale for which is used where)? Are there
  screens missing loading states entirely?
- **Error boundaries** — do errors in one component crash the whole page,
  or are they contained? Are error messages helpful and actionable?
- **Animation and transitions** — are transitions smooth and purposeful?
  Are there jarring state changes that could benefit from animation, or
  gratuitous animations that slow the user down?
- **Form handling patterns** — are forms consistent in layout, validation
  timing (on-blur, on-submit), and error display? Do multi-step forms
  preserve progress?
- **Modal and overlay patterns** — are modals used consistently in size,
  placement, and dismissal behaviour? Can all modals be closed with Escape?
  Are they used appropriately (not for simple messages)?
- **Toast and notification patterns** — are success/error/info notifications
  consistent in appearance, position, and duration? Are they used for the
  right scenarios?
