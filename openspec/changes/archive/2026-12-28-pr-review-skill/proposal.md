## Issue

`TOOLS-10` (migrated from `dougis-org/agent-templates#9`)

## Why

- **Problem statement:** The only production-grade multi-aspect PR review in our
  stack is the Claude Code marketplace plugin `pr-review-toolkit`
  (`pr-review-toolkit:review-pr`), which is a hard dependency of the review gate
  in `dougis-org/openspec-shared` . It is Claude-Code-only, lives outside our
  repositories, and cannot run on our other supported agent surfaces (`.github/`
  Copilot, `.gemini/` , `.codex/` , `.agent/` , `.agents/` , `.devin/` , or
  plain CLI). Meanwhile, this repo carries an unrelated, Copilot/MCP-bound
  review path (`.github/prompts/review-pr.prompt.md`,
  `.claude/commands/review-pr.md` , `.github/agents/code-review.agent.md` ) with
  a different output shape.
- **Why now / impact:** Companion ticket `TOOLS-7` in
  `dougis-org/openspec-shared` is blocked on this toolkit existing with a stable
  output contract and clear installable unit so `bootstrap.sh` can install it
  and the OpenSpec review gate can reference it across all agent surfaces.
- **Current vs desired behavior:**
  - *Current:* PR review either requires installing an external Claude-only
    marketplace plugin or falls back to Copilot/MCP-bound prompts with
    inconsistent output.
  - *Desired:* A single, self-contained, agent-agnostic multi-persona PR review
    toolkit (`pr-review-toolkit/`) in `dougis-org/agent-templates` with six
    specialized reviewer personas (`code`, `tests` , `errors` , `types` ,
    `comments` , `simplify` ), a coordinating driver that selects applicable
    personas from the diff and dispatches them as parallel sub-agents (with
    sequential fallback when a surface cannot spawn sub-agents), an optional
    OpenSpec + ticket acceptance-criteria pre-step, per-surface tool-mapping
    tables, and a single machine-readable output contract verified by tests.
- **Constraints, assumptions, edge cases:**
  - *Constraints:* Zero vendor-specific tool names (`github/*`, `execute/*` ,
    `Task` , MCP names) and zero Claude-only frontmatter (`allowed-tools`,
    `model` , `color` ) inside the reviewer definitions. No marketplace plugin
    install or external network dependency at review time.
  - *Assumptions:* Consuming repos install `pr-review-toolkit/` as a
    self-contained directory plus thin surface adapters. Target repos may or may
    not use OpenSpec; the pre-step detects `openspec/` automatically and
    degrades gracefully when absent.
  - *Edge cases:* Surfaces without sub-agent support must run selected aspects
    sequentially in one context and state that they did so; `simplify` runs only
    after the other aspects pass (opt-in); findings with confidence < 80 are
    filtered out.

## Scope

### In Scope

- Self-contained `pr-review-toolkit/` installable directory containing:
  - Six portable, agent-agnostic reviewer persona definitions (`code`, `tests` ,
    `errors` , `types` , `comments` , `simplify` ) with portable frontmatter
    (`name`, `description` , `aspect` ), where `simplify` explicitly reviews
    complexity and duplication both within the changed code and across the
    repository (checking for existing utilities/patterns to reuse).
  - Coordinating driver specification that:
    1. Determines review scope (working tree diff or PR via `gh pr view` /`gh pr
       diff`).
    2. Runs an OpenSpec + ticket acceptance-criteria pre-step: checks for
       `openspec/` in the target repo (active change `proposal.md` , `design.md`
       , `specs/**/*.md` , `tasks.md` ) and/or linked ticket acceptance
       criteria, feeding them into the review context.
    3. Selects applicable aspects from the changed files (`code` always; `tests`
       , `errors` , `types` , `comments` based on diff; `simplify` opt-in after
       others pass).
    4. Dispatches selected aspects as parallel sub-agents on surfaces that
       support sub-agents (falling back to sequential execution in one context
       when unsupported, and stating so).
    5. Aggregates findings into the stable `# PR Review Summary` output contract
       (with `aspect` , `file:line` , severity band, confidence ≥ 80, and
       concrete fix suggestion) and optionally posts PR review comments.
  - Per-surface tool-mapping tables mapping abstract capabilities ("read a
    file", "search the repo", "run a command", "spawn a sub-agent", etc.) to
    concrete tools for every supported surface (Copilot, Claude Code, Gemini,
    Codex, Antigravity, Devin, plain CLI / `hc` /`herdr`).
  - Output contract documentation and migration note mapping the legacy 9-step
    workflow and summary template onto the new toolkit.
- Thin surface adapters referencing `pr-review-toolkit/` for `.github/prompts/`
  , `.github/agents/` , `.claude/commands/` , `.claude/skills/` , `.gemini/` ,
  `.codex/` , `.agent/` , `.agents/` , `.devin/` , and plain-CLI invocation.
- Automated contract test in `.github/prompts/__tests__/` asserting the output
  contract, portable frontmatter, absence of vendor tool names, and aspect
  selection rules.
- Deprecation notices on `.github/prompts/review-pr.prompt.md` ,
  `.claude/commands/review-pr.md` , and `.github/agents/code-review.agent.md`
  naming the replacement.
- Updates to `README.md` and `TICKET_FLOW.md` documenting `pr-review-toolkit/` ,
  the aspect list, output contract, and sync/install instructions.

### Out of Scope (non-goals)

- Replacing the human review checkpoint in `TICKET_FLOW.md`.
- Auto-fixing findings inside the review (`simplify` is opt-in and separate).
- Becoming a linter or static analyzer — findings remain advisory with severity
  and confidence.
- Copying or vendoring code from the Anthropic `pr-review-toolkit` marketplace
  plugin (written fresh, agent-agnostic).
- Modifying `dougis-org/openspec-shared` (`bootstrap.sh`,
  `openspec-apply-change` , `openspec-review-code` — tracked in `TOOLS-7` and
  `openspec-shared#23` ).

### New Capabilities

- `pr-review-toolkit` — Self-contained, agent-agnostic multi-persona PR review
  toolkit (`pr-review-toolkit/`) with 6 specialized aspects, coordinating driver
  with parallel sub-agent dispatch and sequential fallback, OpenSpec/ticket
  acceptance-criteria pre-step, per-surface tool-mapping tables, stable output
  contract, surface adapters, contract tests, and legacy review path
  deprecation.

### Modified Capabilities

- None (no existing specs in `openspec/specs/`).

## Risks

- **Adapter drift across surfaces:** Maintaining thin adapters across 8+ agent
  surfaces could diverge from `pr-review-toolkit/` . *Mitigation:* Keep all
  reviewer logic, driver logic, and contract rules strictly inside
  `pr-review-toolkit/` ; surface adapters are minimal pointers/wrappers verified
  by the contract test.
- **Breaking existing callers of legacy review prompts:** Repos or workflows
  still invoking `.github/prompts/review-pr.prompt.md` ,
  `.claude/commands/review-pr.md` , or `.github/agents/code-review.agent.md`
  could break if deleted immediately. *Mitigation:* Retain the three files with
  a clear deprecation notice and migration note; do not delete them in this
  change.
- **Token cost of 6 personas:** Running all 6 personas on every trivial diff
  wastes tokens. *Mitigation:* The coordinating driver selects only applicable
  aspects from the diff (`code` always; others conditional; `simplify` opt-in
  after pass).

## Open Questions

- No unresolved ambiguity exists. All open questions from `TOOLS-10` were
  resolved with the owner:
  - Change name: `pr-review-skill` (branch `TOOLS-10/pr-review-skill`).
  - Installable unit: `pr-review-toolkit/` directory plus thin surface adapters.
  - Ticket/AC review: optional pre-step that checks for `openspec/` artifacts in
    the target repo (when present) and ticket acceptance criteria, feeding them
    into the review.
  - Execution model: multi-persona skill dispatching selected aspects as
    parallel sub-agents (with sequential fallback when a surface cannot spawn
    sub-agents).

## Change Control

If scope changes after approval, update `proposal.md` , `design.md` ,
`specs/**/*.md` , and `tasks.md` before implementation starts.
