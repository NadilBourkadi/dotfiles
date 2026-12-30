## Examples

Good examples:

> **medium — Different navigation patterns across tab sections**
> The "Home" tab in `Sources/Views/HomeView.swift` uses a navigation stack
> with push transitions, while the "Settings" tab in
> `Sources/Views/SettingsView.swift` uses modal presentations for detail
> screens. Users experience inconsistent back-navigation behaviour depending
> on which section they're in. **Suggestion:** standardise on navigation
> stack within tabs, reserving modals for creation flows and confirmations.

> **low — Inconsistent use of system SF Symbols vs custom icons**
> The tab bar uses SF Symbols (`house.fill`, `gear`) but the toolbar in
> `Sources/Views/DetailView.swift` uses custom PNG icons for share and
> delete actions. The custom icons have different visual weight and don't
> adapt to Dynamic Type or accessibility bold text. **Suggestion:** replace
> custom icons with SF Symbols where system equivalents exist.

## Checks

### Swift / iOS-specific

- **HIG compliance** — does the app follow Apple's Human Interface
  Guidelines for common patterns (navigation, tab bars, modals, action
  sheets)? Are there custom implementations where system components would
  be more appropriate?
- **System component usage** — are standard UIKit/SwiftUI controls used
  where they fit? Are there custom-built components that replicate system
  behaviour but miss edge cases (Dynamic Type, dark mode, accessibility)?
- **Navigation pattern consistency** — is navigation consistent across
  sections? Are push, modal, and sheet presentations used for their
  intended purposes?
- **Adaptive layouts and Dynamic Type** — do screens adapt to different
  device sizes and text size settings? Are there layouts that break with
  larger accessibility text sizes?
- **SF Symbols usage** — are SF Symbols used consistently? Do they match
  the app's weight and style? Are there custom icons where SF Symbols
  equivalents exist?
- **Haptic feedback patterns** — is haptic feedback used consistently for
  similar interactions? Are there important actions that lack feedback or
  trivial actions with disproportionate feedback?
- **System colour scheme and dark mode** — does the app use semantic colours
  that adapt to light/dark mode? Are there hardcoded colours that break in
  one mode?
- **Accessibility** — are VoiceOver labels meaningful? Are accessibility
  traits set correctly (button, header, link)? Are custom gestures
  accessible via alternative means? Can the app be used fully with Voice
  Control?
- **Gesture consistency** — are swipe actions, long-press menus, and other
  gestures consistent across similar screens? Do they match system
  conventions?
