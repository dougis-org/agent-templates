# Tasks

Follow `openspec-apply-change` for implementation, pre-commit review,
CI-equivalent validation, and PR handling; follow `openspec-archive-change`
for archive and cleanup.

Ownership: Implementer: change assignee | Reviewer(s): repository reviewers |
Required approvals: change owner for apply and required PR reviewers.

## Execution

Write the failing test first. Run the contract suite with
`python3 -m unittest discover -s .github/prompts/__tests__ -p 'test_*.py'`.

- [ ] 1. Add the fixture-backed contract suite, toolkit layout, portable
  personas, capability map, and thin adapters with invocation docs.
  Verify: contract suite checks the installed layout and a fresh local
  installation starts the driver after tasks 2–4. Tests: T01, T15.
- [ ] 2. Add scope resolution and the OpenSpec/ticket criteria pre-step with
  evidence-handling docs and normal, empty, and error fixtures.
  Verify: fixture reviews use the intended diff and identify context
  presence or absence. Tests: T02–T05.
- [ ] 3. Add selection, parallel dispatch, sequential fallback and the
  deferred `simplify` stage with repository-wide evidence. Document trigger
  rules and run-mode diagnostics.
  Verify: fixture runs record selected and completed personas, dispatch
  order, and change-related simplification findings. Tests: T06–T11.
- [ ] 4. Add aggregation, the stable summary with its documented schema,
  and opt-in commenting. Document incomplete-run diagnostics and use an
  incomplete report as the alert to investigate missing coverage.
  Verify: contract suite parses normal, empty and incomplete reports;
  observing PR adapter calls confirms that only explicit requests publish.
  Tests: T12, T13.
- [x] 5. Retain the old entry points with notices and document migration
  from the old workflow and summary in the toolkit, README, and
  `TICKET_FLOW.md`.
  Verify: contract suite checks legacy paths and links; compare workflow
  documentation to the existing human checkpoint. Tests: T14.
- [ ] 6. Run end-to-end acceptance and CI-equivalent validation.
  Verify: contract suite, fixture runs, Markdownlint, and
  `openspec validate pr-review-skill --strict`. Tests: T01–T15.

## Traceability

- Portable toolkit entry point
  - Installed toolkit starts the same driver → task 1
- Review the requested change
  - Scope is resolved for local and remote inputs → task 2
  - An unavailable diff is not a clean review → task 2
- Acceptance criteria use repository and ticket evidence
  - OpenSpec and ticket criteria inform review → task 2
  - Missing context does not imply verification → task 2
- Diff-driven persona orchestration
  - Only applicable reviewers start → task 3
  - Supported hosts dispatch parallel sub-agents → task 3
  - Unsupported hosts disclose sequential fallback → task 3
  - A failed persona does not pass review → task 3
- Opt-in simplify checks changed and existing code
  - Simplify examines local and repository-wide patterns → task 3
  - Simplify does not run without opt-in or after a failed first pass → task 3
- Stable advisory review summary
  - The same report contract covers findings and empty results → task 4
  - Publishing is deliberate → task 4
- Legacy entry points have a documented migration
  - Existing callers can migrate without breaking → task 5
- Offline local review
  - The standalone toolkit runs without external services → tasks 1, 6

## Workflow follow-up

- The implementation is done when its PR is merged with every required CI
  check green. Do not waive, lower, skip, or disable a check; raise incorrect
  gates with the change owner.
- The change is done after `openspec-archive-change` syncs the spec delta and
  completes archive and cleanup.
