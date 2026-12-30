## Examples

Good examples:

> `Sources/Services/AuthManager.swift:L63` — `self` is captured strongly in
> this closure passed to `URLSession.dataTask`. Since `AuthManager` also
> holds a reference to the session, this creates a retain cycle.
> **Fix:** capture `[weak self]` and guard-let at the top of the closure.

> `Sources/ViewModels/OrderViewModel.swift:L28-L35` — `fetchOrders()` is
> called from `viewDidLoad` but is not marked `@MainActor`, yet it updates
> `@Published` properties that drive the UI. This will trigger a runtime
> warning and potentially a crash on iOS 17+. **Fix:** annotate the method
> with `@MainActor` or dispatch the property updates to the main actor.

## Checks

### Swift-specific

- **Memory management** — retain cycles from strong `self` capture in
  closures, missing `[weak self]` or `[unowned self]`, delegates not declared
  `weak`, large objects held longer than necessary
- **Optionals** — force-unwraps (`!`) without guaranteed non-nil context,
  deeply nested optional chaining that silently swallows nil, implicitly
  unwrapped optionals (`!`) used outside IBOutlet/legacy interop
- **Concurrency (Swift Concurrency)** — data races from missing `Sendable`
  conformance, `@MainActor` missing on UI-updating code, blocking calls
  on the main actor, `Task` without proper cancellation handling,
  `nonisolated` used to silence warnings without verifying safety
- **Error handling** — `try!` or `try?` swallowing errors that should
  propagate, `catch` blocks that silently discard the error, throwing
  functions that don't document failure cases
- **SwiftUI / UIKit patterns**
  - `@State` used for reference types (should be `@StateObject` or
    `@Observable`)
  - Missing `Equatable` conformance causing unnecessary view redraws
  - `onAppear` work that should be in `.task` (for automatic cancellation)
  - Force-casting cells or segue destinations without safe unwrapping
  - Missing accessibility labels, traits, or dynamic type support
- **API & data layer** — `Codable` conformance missing for new model fields,
  forced `JSONDecoder` without handling decoding errors, URL construction
  via string interpolation instead of `URLComponents`
- **Performance** — expensive work on the main thread, missing `lazy` for
  heavyweight properties, large collections copied on mutation (value type
  semantics), image decoding or resizing on the main queue
- **Testing** — `XCTAssert` without a meaningful message, async tests
  missing `fulfillment(of:)` expectations, test doubles with hardcoded
  return values that don't reflect real API shapes
