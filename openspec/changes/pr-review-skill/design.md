# Design

## Context

- `pr-review-toolkit/` is the canonical installable directory. Its driver is
  the single entry point; persona definitions, the tool capability map, and the
  report contract are part of the same package. Surface adapters resolve the
  toolkit relative to the consuming repository.
- The existing Copilot prompt runs ticket, metadata, quality and output steps
  inline. The Claude command delegates to that prompt and remaps its tools;
  the Copilot agent supplies quality rules and host-specific tooling. The new
  toolkit is independent of all three.
- The toolkit's public integration point is the review entry point and report
  format, not changes to the downstream OpenSpec gate (tracked in `TOOLS-7`).

## Goals / Non-Goals

See proposal.

## Decisions

### Decision 1: A portable core and thin adapters

- **Choice:** Store one driver, six Markdown personas, a capability map, and
  report documentation in `pr-review-toolkit/`. Keep native invocation and
  tool translation in adapters or the mapping table, not the personas.
  Duplicating the prompts per host would be easier to install independently
  but would create several sources of truth.
- **Proposal element:** Installable unit, reviewer definitions, mappings, and
  adapters across all supported surfaces.
- **Requirements and testability:** Each adapter starts the canonical driver;
  personas use only `name`, `description`, and `aspect` as frontmatter.
  Contract tests resolve adapter targets and detect vendor-specific persona
  directives. A clean-repository smoke test verifies the package and adapter
  need neither the old prompts nor a marketplace install.

### Decision 2: Resolve review scope and evidence in the target repository

- **Choice:** Resolve a working-tree diff or use PR metadata and diff through
  `gh pr view` and `gh pr diff` (or their mapped capability). Read repository
  evidence for the reviewed version, not from the toolkit checkout or an
  unrelated local branch. When reviewing acceptance criteria, look for the
  target repo's `openspec/` and identify relevant active deltas from the diff
  or an explicit PR/ticket reference. Read the proposal, design, specs and
  tasks that exist for that change. Evaluate OpenSpec scenarios and linked
  ticket criteria together; give personas the diff and applicable evidence.
  Do not substitute an unrelated OpenSpec change when none can be matched.
- **Proposal element:** Working-tree/PR scope and optional acceptance criteria
  and OpenSpec pre-step.
- **Requirements and testability:** Report each criterion's source, result and
  evidence, or report unavailable context without inventing coverage. A diff
  that cannot be obtained is an incomplete review, not a clean one. Exercise
  both scope paths, independent availability of the two evidence sources and
  a failed fetch. Local review works without a network; remote PRs, optional
  ticket lookups and optional publishing can need access to their hosts.

### Decision 3: Select personas before dispatch and stage simplify

- **Choice:** The driver always selects `code` for a valid review scope and
  selects `tests` for behavior or test changes, `errors` for changed failure
  paths, `types` for changed type definitions or typed interfaces, and
  `comments` for changed comments or documentation of behavior. Selection is
  based on diff evidence, not enabled globally. Dispatch each applicable
  first-pass persona as a separate sub-agent and dispatch independent
  personas in parallel. When the host cannot spawn sub-agents, run the same
  selected personas sequentially in one context and disclose that mode.
- **Choice:** Run `simplify` only when opted in and all first-pass personas
  complete without blocking or warning findings. It examines complexity and
  duplication both inside the changed code and against the broader target
  repo. Follow relevant callers, modules and existing helpers or patterns
  outside the diff to assess avoidable cross-repo complexity and existing
  reuse; cite that evidence while anchoring findings to the reviewed change.
  Unrelated cleanup and automatic edits stay out of scope.
- **Proposal element:** Coordinated multi-persona execution and
  repository-wide simplification.
- **Requirements and testability:** Record the selected and completed aspects
  and run mode. Exercise diff-driven selection, dispatch order, fallback,
  incomplete personas, and the simplify opt-in gate with fixtures, including
  a reusable helper and a caller in unchanged files. Only selected personas
  run; failed dispatch must not silently count as passed coverage.

### Decision 4: One advisory report for humans and consumers

- **Choice:** Emit `# PR Review Summary` with a fenced JSON object for
  automation. The contract records scope, execution mode, selected/completed
  aspects, acceptance criteria results, review status and a findings array.
  A finding contains the aspect, changed-file `path:line`, severity
  (`blocking`, `warning`, or `suggestion`), confidence from 80 to 100, and a
  concrete fix. Keep empty arrays explicit. Summarize repeated observations
  as one finding without losing supporting evidence. Markdown-only prose or
  per-host reports are harder for downstream consumers to parse.
- **Proposal element:** Stable machine-readable summary and optional PR
  review comments.
- **Requirements and testability:** Parse the report from every adapter with
  the same contract, including clean and incomplete cases; exercise the
  confidence boundary. The toolkit is review-only; publish comments only
  when requested for a PR, and never approve, merge, or edit the code.

### Decision 5: Retain legacy entry points while documenting migration

- **Choice:** Keep the three legacy files with notices pointing to the new
  entry point. Map legacy ticket/context and metadata steps to scope/evidence,
  acceptance criteria to the criteria results, quality and business logic to
  the relevant personas, duplication/complexity to `simplify`, and comments
  and ratings to the new report and optional publishing. Update the README
  and ticket workflow with install/sync instructions and keep the human
  checkpoint intact.
- **Proposal element:** Compatibility, contract documentation, and workflow
  documentation.
- **Requirements and testability:** Check all notice targets and docs entry
  points, that prior entry points still exist, and that the migration table
  explains coverage and output changes without duplicating the driver.

## Risks / Trade-offs

See proposal.

## Rollback / Mitigation

If an adapter cannot start the driver, or a consumer cannot parse the agreed
report, revert that installation to the retained legacy entry point and
remove the new adapter and toolkit together. No data migration is required.
Confirm the legacy review still runs and returns its original summary.

## Operational Blocking Policy

Follow `openspec-apply-change` for required CI, security, and human review
gates. At the first non-recoverable gate failure, report the failing check and
evidence to the maintainer and pause rather than waiting or bypassing the
gate. Do not merge while any required gate is unresolved.

## Open Questions

See proposal.
