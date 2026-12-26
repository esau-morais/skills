---
name: tdd
description: "Use before writing, adding or keeping any test, in feature work as well as bug fixes, and when asked to clean up, prune or speed up a test suite. Also use when fixing a bug that has a cheap local test target (an existing Jest or Vitest file nearby), or when the user asks for TDD, a failing test, or a regression test. Skip the failing-test step when the test path is unclear, expensive, or integration-heavy."
---

# TDD

When a bug has a clear, cheap test path, reproduce it in a test before you change production code. The test fails before the fix and passes after it.

The same bar applies to every test written during feature work. Most unnecessary tests come from there, when someone adds a test for each component or hook out of habit. Each test costs CI time and review time, and it breaks on refactors that change nothing users see.

## Name the bug first

Before writing an `it(...)`, write one sentence that names the bug it catches. Give the input or state, and the wrong output, crash or leak that would follow. "Shows 0 instead of the placeholder when the amount is null" passes. "Renders the component" and "calls onClick" do not. If you can't name the bug, don't write the test. Put that sentence in the test title, phrased as the correct behavior.

Never add these, and delete them where you find them:

- Snapshots, inline snapshots, and "renders without crashing" or "renders the label".
- Assertions on copy, class names, colors, icon presence or DOM structure.
- "Was it called" tests, where the only assertion is that a mock was called, or called with arguments copied from the implementation. Keep one only when the call is a contract with another system and a wrong value would break it, such as a query string the backend parses.
- Over-mocked tests, where the subject is mostly mocks or design-system stubs and the assertion checks the stub.
- Tests that mirror configuration, such as column order, query keys, `staleTime`, route tables, constant maps or prop passthrough.
- Tests of trivial code, such as a `useState` wrapper or a one-line formatter call.
- Tests of dead code. Delete the dead code with them.
- A second test for a path another test already covers.

## Budget

- A bug fix adds one regression test or extends an existing one.
- A feature adds tests only for logic it owns. That means mappers and schemas at the API boundary, permission gates, state transitions, error and empty paths, and security properties such as keeping secrets out of storage, URLs and logs.
- Prefer a pure-function test over a render test. Render only when the behavior lives in the component, such as focus, keyboard handling or a multi-step flow.
- Add to an existing test file before creating a new one. Each file pays for its own environment setup, and a jsdom file uses seconds of CPU before its first test runs. Ten files with one test each cost far more than one file with ten.

## Mocks

- Mock only a boundary the test can't run for real: the network (repository, HTTP client), browser APIs the test environment lacks, timers, hard navigation and heavy third-party UI.
- Use the real module for your own pure code, child components, the router, the data-fetching client and i18n. Testing Library says: "In general, you should avoid mocking out components." Prefer the real object, then a fake, then a mock.
- Before writing `vi.mock` or `jest.mock`, read the project's shared test setup and render helpers. Don't copy a mock from a neighbouring test file. A mock that repeats across files belongs in the shared setup.
- Let the config reset mock state with `clearMocks` or `restoreMocks`. Don't call `clearAllMocks` in each file.
- An assertion that reads back a value the test itself mocked only tests the mock. Delete it.

## Test contracts, not implementation

Before adding a test, ask:

- What would a user or another system see fail without this test?
- Does the typechecker, compiler, linter or a higher-level test already guarantee it?
- Does the test protect a contract our code owns, or does it repeat an external system's documentation?
- Would the test still be useful if the implementation, UI structure, command registration or provider payload changed?

Skip the test when it would only show that a feature exists, a command is registered, a component renders a particular structure, or typed code satisfies its types. A typecheck is enough for those.

Be selective in these areas:

- **External providers.** Test how our adapter maps the provider's result, handles errors and preserves behavior that callers rely on. Don't build a second test suite for the vendor. Use the smallest fixture that tests our mapping, so the test isn't tied to the vendor's whole payload. Add a provider contract test only when our code owns a compatibility guarantee that a typecheck cannot catch.
- **UI and UX.** Test state transitions, accessibility behavior, and visible regressions that would be costly to miss. Remove tests for markup, styling, layout and registration. Check the UI by hand or in a browser when that tells you more than a brittle test.
- **Feature wiring.** Don't test that a route, command, handler or feature registers when types or a cheap smoke check cover it. Test the behavior reached through it, and only when there is a contract to protect.

When you touch an area and find an existing test that proves only one of these things, remove or simplify it.

## Cleaning up a suite

When asked to prune tests, delete them. Don't rewrite them.

1. Measure test count, wall time and CPU time.
2. Remove a whole file when no test in it names a bug. Remove the helpers and imports that the deletions left unused.
3. For each file you keep, name the kind of bug it protects against.
4. Fix or delete failing tests before turning a suite on in CI. A failing test is either a real bug, which you report and fix, or a stale test, which you delete.
5. Measure again with the same command and worker count.

## Workflow

1. **Understand the bug.** Identify the intended behavior, current behavior, affected path and smallest reproduction.
2. **Choose the narrowest useful check.** Prefer the closest existing check that exercises a contract we own. A typecheck, lint, smoke, manual or browser check may be better than a new test.
3. **Write the failing test first.** Add the smallest test that would have caught the bug. It encodes the intended behavior, not the current implementation.
4. **Run it before fixing.** Confirm it fails for the intended reason. If it passes, or fails for another reason, correct the test or the reproduction before you edit the implementation.
5. **Fix the bug.** Make the smallest production change that gives the intended behavior and keeps nearby contracts.
6. **Rerun the test.** Confirm it passes.
7. **Check nearby code.** Run adjacent tests, type checks, lint or scenario checks when the change carries broader risk.

## When a failing test is impractical

Skip the new test if it would need broad setup, brittle mocks, slow end-to-end infrastructure, production-only state, vague reproduction steps or large unrelated fixture changes. A bad test is worse than no new test. A test is bad when it does any of these:

- mostly tests mocks
- encodes current implementation details
- depends on timing or unrelated global state
- needs expensive infrastructure for a small fix
- would be deleted right after it proves the fix

Don't skip the regression step silently. Before fixing, say why a failing test is impossible or not worth the cost. Then run the closest check available, such as a targeted script, a manual reproduction command, browser automation, a log assertion or a focused integration check.

If verification found the bug after the fix was written, revert the fix, show the test fail, then restore the fix. That counts as failing-before evidence.

## Guardrails

- Don't change tests to match a wrong implementation.
- Don't weaken an assertion unless the expected behavior has changed and the reason is clear.
- Keep the regression test on the bug. Avoid broad fixture changes and unrelated coverage.
- If the bug is flaky, make the test deterministic where possible and write down what it checks.
- If the bug belongs to a broader class of failures, land the focused regression test first. Then consider tests for the siblings.

## Final response

Report the evidence as well as the outcome:

- Each test added, with the bug it catches. Delete a test that has none.
- The test or check that failed before the fix, and the failure it produced.
- The test run that passed after the fix, and any nearby checks.
- If you could not show a failure before the fix, the reason and the closest check you used instead.
