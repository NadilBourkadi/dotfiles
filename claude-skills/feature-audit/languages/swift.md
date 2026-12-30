## Examples

Good examples:

> **quality-of-life — Widget for glanceable information**
> The app tracks data that users check frequently, but requires opening the
> full app every time. A WidgetKit widget showing key stats on the home
> screen would reduce friction for the most common use case.
> **Builds on:** existing data layer in `Sources/Services/DataService.swift`.
> **Effort:** medium

> **power-user — Shortcuts integration for key actions**
> Core actions like "add new item" and "show summary" require navigating
> the full UI. Exposing these via App Intents / Siri Shortcuts would let
> users trigger them from the home screen, Spotlight, or Siri.
> **Builds on:** existing action methods in view models.
> **Effort:** medium

## Checks

### Swift / iOS-specific

- **System integration** — could the app benefit from widgets (WidgetKit),
  Shortcuts (App Intents), share extensions, or other system extension
  points?
- **Offline capabilities** — does the app handle no-network scenarios?
  Is there local caching for data that was previously fetched?
- **CloudKit and iCloud sync** — would users benefit from syncing data
  across devices? Is there state that should persist beyond a single device?
- **Push notifications** — are there events the user should know about
  without opening the app?
- **Accessibility features** — beyond VoiceOver basics, are there
  opportunities for Dynamic Type support, reduced motion alternatives,
  or custom accessibility actions?
- **Handoff and Universal Links** — could the app benefit from continuity
  features or deep linking from the web?
- **App Clips** — is there a lightweight entry point that could work as an
  App Clip for first-time or casual users?
- **StoreKit and monetisation** — if applicable, is there a path to
  sustainable monetisation (subscriptions, tips, premium features)?
