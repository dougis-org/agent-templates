# PR Review Toolkit Specification

## Purpose

Provide one portable pull request review workflow that uses relevant
repository requirements, delegates to specialized personas, and emits the
same machine-readable review summary across supported agent surfaces.

## Requirements

### Requirement: Portable toolkit entry point

The toolkit SHALL ship one canonical driver, six portable personas, a surface
capability map, and thin entry points for Copilot, Claude Code, Gemini, Codex,
Antigravity, Devin, and plain CLI (including `hc` and `herdr`).

#### Scenario: Installed toolkit starts the same driver

- **Given** a target repository with the toolkit and a supported adapter
- **When** the reviewer invokes that adapter
- **Then** it resolves the canonical driver in the target repository
- **And** the persona set is exactly `code`, `tests`, `errors`, `types`,
  `comments`, and `simplify`
- **And** each persona declares `name`, `description`, and `aspect`, without
  vendor-specific tool names or host-only frontmatter

### Requirement: Review the requested change

The driver SHALL obtain the requested working-tree or PR diff and use the
matching target repository when reading files and searching for evidence.

#### Scenario: Scope is resolved for local and remote inputs

- **Given** either a local repository with working-tree edits or a PR
  reference with available metadata and diff
- **When** the driver begins the review
- **Then** it reviews the local edits or the referenced PR diff respectively
- **And** it reads evidence from the corresponding repository version

#### Scenario: An unavailable diff is not a clean review

- **Given** a requested review whose diff cannot be obtained
- **When** the driver attempts to resolve scope
- **Then** the report is incomplete and identifies the missing diff
- **And** the driver does not dispatch personas for an unverified scope

### Requirement: Acceptance criteria use repository and ticket evidence

The driver SHALL support an acceptance-criteria pre-step that checks for
`openspec/` in the target repository, uses available artifacts for the
relevant active change, draws from linked ticket criteria when available,
and passes applicable evidence into the review.

#### Scenario: OpenSpec and ticket criteria inform review

- **Given** a reviewed change with matching OpenSpec artifacts, linked
  ticket criteria, or both
- **When** the driver gathers and validates acceptance criteria
- **Then** it uses the relevant proposal, design, spec deltas, and tasks
  that exist, together with any available ticket criteria
- **And** criteria results identify their source, status, and review evidence
- **And** selected personas receive the applicable context

#### Scenario: Missing context does not imply verification

- **Given** the target repository lacks relevant OpenSpec artifacts or the
  linked ticket cannot be read
- **When** the pre-step runs
- **Then** the driver records that the source is unavailable, uses available
  evidence, and continues the diff review without fabricating criteria

### Requirement: Diff-driven persona orchestration

The driver SHALL select `code` and the applicable `tests`, `errors`, `types`,
and `comments` personas based on the diff. It SHALL dispatch selected
independent personas as parallel sub-agents or use sequential execution in
one context if sub-agent spawning is unavailable.

#### Scenario: Only applicable reviewers start

- **Given** a diff that changes a typed interface and its failure handling
  but contains no comment or documentation changes
- **When** the driver selects personas
- **Then** it selects `code`, `tests` for the changed behavior, `types`, and
  `errors`, but not `comments`

#### Scenario: Supported hosts dispatch parallel sub-agents

- **Given** multiple selected first-pass personas and a host with parallel
  sub-agents
- **When** the driver starts those reviews
- **Then** it starts a separate sub-agent for each before awaiting results
- **And** the report identifies the execution mode and completed aspects

#### Scenario: Unsupported hosts disclose sequential fallback

- **Given** a host without sub-agent spawning
- **When** the driver runs the selected personas
- **Then** it runs the same personas one at a time in one context
- **And** the report discloses sequential fallback

#### Scenario: A failed persona does not pass review

- **Given** a selected persona fails to return a review
- **When** the driver aggregates available results
- **Then** it marks the review incomplete and the persona not completed
- **And** it preserves findings from completed reviews

### Requirement: Opt-in simplify checks changed and existing code

The driver SHALL run `simplify` only when requested and the first-pass
personas pass. The persona SHALL assess both complexity and duplication
inside the changed code and across related parts of the target repository.

#### Scenario: Simplify examines local and repository-wide patterns

- **Given** an opted-in review whose first-pass personas complete without
  blocking or warning findings
- **And** the change repeats an existing helper and creates an avoidable
  indirection across an unchanged caller, as well as duplication or
  complexity within the changed code
- **When** the driver runs `simplify` after the first pass
- **Then** the persona assesses the changed code and searches unchanged
  files for related uses, reusable helpers, or simpler established patterns
- **And** findings anchor to changed lines, cite relevant unchanged evidence,
  and propose concrete improvements without editing the repository

#### Scenario: Simplify does not run without opt-in or after a failed first pass

- **Given** simplification was not requested or the first pass is incomplete
  or returns a blocking or warning finding
- **When** the driver finishes the first pass
- **Then** it does not dispatch `simplify`

### Requirement: Stable advisory review summary

The driver SHALL emit `# PR Review Summary` with a machine-readable findings
array containing aspect, changed-file location, severity, confidence of
at least 80, and a concrete fix. It SHALL also include scope, execution mode,
review status, selected and completed aspects, and criteria results.

#### Scenario: The same report contract covers findings and empty results

- **Given** persona results with findings below and at the confidence
  threshold or with no findings
- **When** the driver renders the report
- **Then** its fenced JSON parses using the documented schema
- **And** it drops findings below 80, preserves valid findings at 80 and
  above, and uses empty arrays when there are no results to include

#### Scenario: Publishing is deliberate

- **Given** a review is complete
- **When** the driver renders its summary
- **Then** it publishes PR review comments only for a PR and only if requested
- **And** it does not edit source, approve, or merge

### Requirement: Legacy entry points have a documented migration

The repository SHALL retain and deprecate its three legacy review files,
document how their workflow and summary map to the toolkit, and provide
install and sync instructions without removing the human review checkpoint.

#### Scenario: Existing callers can migrate without breaking

- **Given** an existing caller uses a legacy Copilot prompt, Claude command,
  or Copilot code-review agent
- **When** it opens the legacy entry point or reads the migration docs
- **Then** the old file still exists and names the replacement
- **And** README and ticket workflow docs explain how to invoke, interpret,
  and install the toolkit while retaining the human checkpoint

### Requirement: Offline local review

The toolkit MUST NOT require marketplace or other network access to review
a working-tree diff using local evidence. See functional scenario: Scope is
resolved for local and remote inputs.

#### Scenario: The standalone toolkit runs without external services

- **Given** the toolkit and a local adapter are installed in a clean
  repository and access to external services is disabled
- **When** a working-tree review uses only local evidence
- **Then** the toolkit completes the review without trying to install
  external components or reach a remote service
