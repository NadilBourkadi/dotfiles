## Examples

Good examples:

> **high — View controller with mixed networking, UI, and business logic**
> `Sources/Controllers/OrderViewController.swift` is 600+ lines and directly
> calls `URLSession`, parses JSON, applies business rules, and updates UI
> elements. This makes the screen untestable and any change risks breaking
> unrelated behaviour. **Suggestion:** extract networking into a service,
> business rules into a view model, and keep only UI binding in the view
> controller. **Effort:** large

> **medium — Duplicated API call code across multiple services**
> `Sources/Services/UserService.swift` and `Sources/Services/OrderService.swift`
> both contain nearly identical `makeRequest()` methods handling auth headers,
> JSON decoding, and error mapping. **Suggestion:** extract a shared
> `APIClient` that handles common request/response logic. **Effort:** medium

## Checks

### Swift-specific

- **Architecture pattern** — is MVVM, MVC, coordinator, or clean
  architecture applied consistently? Are there screens that break the
  pattern, mixing concerns that other screens separate?
- **Protocol-oriented design** — are protocols used to define clear
  contracts between layers? Are there unnecessary protocol conformances or
  protocols with only one conforming type that add complexity without value?
- **Dependency injection** — are dependencies injected via initialisers or
  hardcoded with singletons? Can components be tested with mock dependencies?
- **SPM module boundaries** — if the project uses Swift Package Manager for
  modularisation, are module boundaries meaningful? Are there modules with
  excessive cross-dependencies that defeat the purpose of separation?
- **Actor isolation strategy** — is the concurrency model clear? Are actors
  used where shared mutable state exists? Is `@MainActor` applied
  consistently for UI-related code?
- **View layer vs domain separation** — are SwiftUI views (or view
  controllers) free of business logic? Is the data transformation done in
  view models or presenters rather than in the view?
- **Data layer and persistence** — is there a clean separation between
  network models, domain models, and persistence models? Are Core Data or
  SwiftData contexts managed in a single place?
- **Error handling strategy** — is there a consistent error type hierarchy?
  Are errors propagated, logged, and presented to the user through a
  uniform mechanism, or does each module handle errors differently?
