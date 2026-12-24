# Tests

Write a failing test or capture a failing fixture run first, make the minimum
change to pass, then refactor. Follow `openspec-apply-change` for workflow.

Keep parameterized inputs and expectations in
`.github/prompts/test-data/pr-review-toolkit-scenarios.json`, following the
existing prompt fixture convention. Use
`.github/prompts/__tests__/test_pr_review_toolkit.py` for deterministic layout,
portability and report contract checks and
`.github/prompts/__tests__/pr-review-toolkit.test.md` for agent runs against
the shared fixtures. Use disposable target repositories for file reads and
search; stub remote lookup and posting when testing failures or writes to
avoid network requirements and real PR comments. Inspect the actual tool
trace and emitted report for orchestration cases; checking for keywords in a
prompt is not evidence that sub-agents ran.

## Test Cases

- [ ] T01 (task 1, scenario: Installed toolkit starts the same driver):
  Resolve the canonical entry point from every adapter, check the tool map
  covers each surface, and assert the exact persona set and frontmatter
  keys. Reject a fixture with a vendor tool name or host-only field.
- [ ] T02 (task 2, scenario: Scope is resolved for local and remote inputs):
  Run fixtures for a local working tree, an empty diff, and a PR whose head
  differs from the local checkout. Use the requested diff and matching
  source version; an empty diff is valid and has no changed-line findings.
- [ ] T03 (task 2, scenario: An unavailable diff is not a clean review):
  Make the diff read fail and verify an incomplete report identifying the
  diff failure, with no reviewer dispatch.
- [ ] T04 (task 2, scenario: OpenSpec and ticket criteria inform review):
  Review fixtures with OpenSpec alone, ticket criteria alone, and both.
  Assert matching OpenSpec artifacts and ticket criteria used are traceable
  to source, status and evidence, and passed to selected personas.
- [ ] T05 (task 2, scenario: Missing context does not imply verification):
  Try a missing `openspec/`, unrelated active change, partial artifacts,
  unavailable ticket, and no requirements sources. Verify that remaining
  context is used, unavailable sources are noted, and no criteria are
  invented. Put an unrelated change in the toolkit checkout to detect
  lookup against the wrong repo.
- [ ] T06 (task 3, scenario: Only applicable reviewers start):
  Parameterize plain code, test-only, failure-path, type/interface, and
  comment/docs diffs plus a typed behavior change with a failure path.
  Assert the exact selected set, including `code`, and exclude unrelated
  personas; cover selection of each conditional persona.
- [ ] T07 (task 3, scenario: Supported hosts dispatch parallel sub-agents):
  Verify separate starts for multiple selected personas before their first
  result is awaited, and verify the reported mode and completed aspects.
- [ ] T08 (task 3, scenario: Unsupported hosts disclose sequential fallback):
  Run the same diff on a host without sub-agents; verify the same selection,
  sequential execution in one context, and explicit mode disclosure.
- [ ] T09 (task 3, scenario: A failed persona does not pass review):
  Make one selected persona fail and verify the other results are kept,
  the failed persona is not counted as complete, and the report is
  incomplete.
- [ ] T10 (task 3, scenario: Simplify examines local and repository-wide
  patterns): Opt in and pass the first stage; verify later dispatch and
  findings for complexity and duplication in the changed code and in
  relation to unchanged code (a caller and a reusable helper). Check the
  cited evidence and suggested improvements, and confirm no source edits.
- [ ] T11 (task 3, scenario: Simplify does not run without opt-in or after a
  failed first pass): Verify no dispatch for opt-out, incomplete first
  pass, blocking findings, or warnings.
- [ ] T12 (task 4, scenario: The same report contract covers findings and
  empty results): Parse emitted reports from fixture runs and assert
  required fields, severity bands, and anchors. Assert filter behavior at
  79, 80 and 100, empty arrays for no results, and an explicit incomplete
  state when coverage is missing.
- [ ] T13 (task 4, scenario: Publishing is deliberate): Use local and PR
  scopes with publishing on and off. Assert comment calls only occur
  for explicitly requested PR comments and no call approves, merges, or
  modifies source files.
- [ ] T14 (task 5, scenario: Existing callers can migrate without breaking):
  Verify the three retained files name a resolvable replacement and the
  inline instructions remain intact. Check the migration mapping and the
  README/workflow docs for install, sync, usage, output, and the unchanged
  human checkpoint.
- [ ] T15 (tasks 1 and 6, scenario: The standalone toolkit runs without
  external services): Install the package and a local adapter in a clean
  target repository with network disabled and no legacy prompt or plugin.
  Run a working-tree review and parse the report; confirm no external
  lookup or install is attempted.
