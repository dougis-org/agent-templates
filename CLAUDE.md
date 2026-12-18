# Claude Code Project Instructions

## Mandatory Guidelines

Read and follow `AGENTS.md` for all work. Its MUST rules override any conflicting guidance.

Key mandates from `AGENTS.md`:

- **Quality First:** All work must meet acceptance criteria, include tests, and pass linting
- **TDD Enforcement:** RED → GREEN → REFACTOR. Tests before production logic
- **Accuracy:** Do not guess. Verify with repo sources or explicit user input
- **No Silent Assumptions:** Document assumptions and open questions explicitly

## Workflow

Follow the end-to-end ticket workflow defined in `TICKET_FLOW.md`:

```
find-next-ticket → plan-ticket → analyze-ticket → work-ticket → review-ticket-work → cut-pr → review-pr
```

For larger initiatives spanning multiple teams, follow `SDLC_INITIATIVE_PLANNING.md`.

## Available Commands

These slash commands map to the GitHub Copilot prompts and agents defined in `.github/prompts/` and `.github/agents/`. Each command references those files directly to avoid duplication.

| Command | Copilot Prompt | Copilot Agent | Purpose |
|---------|---------------|---------------|---------|
| `/project:find-next-ticket` | `.github/prompts/find-next-ticket.prompt.md` | `.github/agents/find-next-ticket.agent.md` | Select next executable GitHub issue |
| `/project:plan-ticket` | `.github/prompts/plan-ticket.prompt.md` | `.github/agents/plan-ticket.agent.md` | Create TDD implementation plan |
| `/project:analyze-ticket` | `.github/prompts/analyze-ticket.prompt.md` | - | Validate a ticket plan for gaps |
| `/project:work-ticket` | `.github/prompts/work-ticket.prompt.md` | `.github/agents/work-ticket.agent.md` | Execute plan with TDD + quality gates |
| `/project:review-ticket-work` | `.github/prompts/review-ticket-work.prompt.md` | - | Review local changes before push |
| `/project:review-pr` | `.github/prompts/review-pr.prompt.md` | `.github/agents/code-review.agent.md` | Review a pull request |
| `/project:cut-pr` | `.github/prompts/cut-pr.prompt.md` | - | Create PR from current branch |
| `/project:sync-agent-templates` | `.github/prompts/sync-agent-templates.prompt.md` | - | Sync .github/ from agent-templates repo |

## Tool Mapping: Copilot MCP → Claude Code

The Copilot prompts and agents reference MCP tools. When executing those workflows in Claude Code, use these native equivalents:

### File Operations

| Copilot MCP Tool | Claude Code Equivalent |
|---|---|
| `desktop-commander/read_file` | `Read` tool |
| `desktop-commander/edit_block` | `Edit` tool |
| `desktop-commander/write_file` | `Write` tool |
| `desktop-commander/create_directory` | `Bash` (`mkdir -p`) |
| `desktop-commander/list_directory` | `Glob` tool or `Bash` (`ls`) |
| `desktop-commander/move_file` | `Bash` (`mv`) |
| `github/get_file_contents` | `Read` tool (local) or `Bash` (`gh api`) |
| `github/create_or_update_file` | `Edit`/`Write` tool + `Bash` (`git commit`) |

### Search & Discovery

| Copilot MCP Tool | Claude Code Equivalent |
|---|---|
| `desktop-commander/start_search` (files) | `Glob` tool |
| `desktop-commander/start_search` (content) | `Grep` tool |
| `deepcontext/search_codebase` | `Task` tool (Explore agent) |

### GitHub & Issue Tracking

| Copilot MCP Tool | Claude Code Equivalent |
|---|---|
| `github/create_pull_request` | `Bash` (`gh pr create`) |
| `github/create_branch` | `Bash` (`git switch -c`) |
| `github/list_branches` | `Bash` (`git branch` / `gh api`) |
| `github/list_commits` | `Bash` (`git log`) |
| `github/push_files` | `Bash` (`git add` + `git commit` + `git push`) |
| `github/search_code` | `Grep` tool or `Bash` (`gh search code`) |
| `github/search_issues` | `Bash` (`gh search issues`) |
| `gh-issues/issue_read` | `Bash` (`gh issue view`) |
| `gh-issues/issue_write` | `Bash` (`gh issue edit` / `gh issue create`) |
| `gh-issues/add_issue_comment` | `Bash` (`gh issue comment`) |
| `gh-issues/search_issues` | `Bash` (`gh search issues`) |
| `gh-actions/*` | `Bash` (`gh run list` / `gh run view`) |

### Testing & Quality

| Copilot MCP Tool | Claude Code Equivalent |
|---|---|
| `run_in_terminal` | `Bash` tool |
| `execute/runTests` | `Bash` (`npm test` or project test command) |
| `markdownlint/*` | `Bash` (`npx markdownlint-cli2`) |
| `codacy-mcp-server/*` | `Bash` (Codacy CLI or CI results) |
| `playwright/*` | `Bash` (`npx playwright test`) |

### Reasoning & Planning

| Copilot MCP Tool | Claude Code Equivalent |
|---|---|
| `sequentialthinking/*` | Built-in reasoning (native to Claude) |
| `agent` (sub-agent delegation) | `Task` tool |

## Shared Includes

These files contain shared guidance referenced by multiple prompts and agents. Read them when the prompt or agent file directs you to:

- `.github/prompts/includes/mcp-tooling-requirements.md` — Tool usage mandate (use tool mapping above for Claude Code equivalents)
- `.github/prompts/includes/ticket-detection.md` — GitHub/Jira platform auto-detection
- `.github/prompts/includes/branch-commit-guidance.md` — Branch naming and commit conventions
- `.github/prompts/includes/signed-commits-requirement.md` — GPG/SSH commit signing toggle
- `.github/prompts/includes/mode-enforcement.md` — Mode requirement template
- `.github/prompts/includes/ac-validation-template.md` — Acceptance criteria table template
- `.github/prompts/includes/issue-severity-scale.md` — Severity classification scale
- `.github/prompts/includes/pre-commit-quality-review.md` — Pre-commit quality checklist
- `.github/agents/includes/tdd-enforcement-cycle.md` — RED/GREEN/REFACTOR cycle

## Instructions

- `.github/instructions/codacy.instructions.md` — Codacy code quality tool configuration
- `.github/instructions/markdown.instructions.md` — Markdown linting rules

## Adapting MCP Tool References

When a Copilot prompt says "use MCP tool X", substitute the Claude Code equivalent from the mapping table above. The workflow logic, phases, quality gates, and behavioral guardrails remain identical — only the tool invocations change.

When a prompt references `.github/prompts/includes/mcp-tooling-requirements.md`, apply its principles (prefer structured tools over raw shell commands) using Claude Code's native tools: `Read`, `Edit`, `Write`, `Glob`, `Grep`, and `Bash` for git/gh CLI operations.

<!-- verity-memory:start -->
## Project Memory

This project has a knowledge graph maintained at `.verity/memory/`. Before starting
non-trivial work, scan `.verity/memory/index.md` for decisions, gotchas, and patterns
that may apply to the change you are about to make. Open specific node files via
the Read tool when the title or scope suggests relevance.

The graph is auto-maintained by Verity. Files at `.verity/memory/_archive/` are
superseded — ignore them unless investigating history.

Knowledge the organization's other repositories learned is mirrored outside the
repo at `~/.verity/orgs/<host>/<owner>/memory/` (`verity memory org` lists it).
Each claim says where it came from; one that is wrong here is demoted for
everyone with `verity memory demote <id> --reason "…"`.

## Quality gate: accepted risks

When the Verity pre-commit/pre-push gate FAILs, fix the findings — that is the
default. Use `verity waive <pattern-id> --file <path> --reason "…"` ONLY to relay
a risk a human has explicitly accepted: a named code-review finding, an ADR, or
the user saying so in this conversation. The --reason must cite that source.

Never waive on your own judgment, to get past a block, or pre-emptively. A waive
binds to the file's current bytes and voids automatically when the file changes,
and every waive is recorded in the run ledger. For a pattern-level false positive
use `verity feedback finding <run-id> <pattern-id> false_positive` instead.

## Post-task reflection

When a task is complete (you've created a PR, the user says "done" or "ship it",
or the work is clearly finished), **draft the reflection yourself** — 1–3
concrete things worth remembering (a decision, a gotcha, or a pattern), each
cited with the files / PR / commands / error-signatures it came from. Skip
entirely if nothing non-obvious happened — that judgement is the ONLY filter,
because nothing reviews the reflection before it lands.

Then record it straight away. There is no confirm step, in any environment:

```bash
verity reflect --user-input - --kind <kind> <<'VERITY_EOF_<random>'
<your draft>
VERITY_EOF_<random>
```

The draft goes through the quoted heredoc, never inside `"…"` on the command
line, where a `"` or `$(…)` in it would run in the shell. Replace `<random>`
with 8 random letters and digits that you pick for this call, the same at both
ends. Text written before you picked them cannot end the heredoc early.

Add `--confirmed` ONLY when the user authored or dictated the words. Without
it the node is stored as `source: agent` — Verity thought this, nobody checked
it. With it, `source: user` at full confidence — a person stands behind this.
Never claim the second for your own draft, however good it is.

**Name the files in the text.** Verity scopes the reflection to the paths it
cites, and a reflection that names no file in this repo is never retrieved for
a later review — it is recorded and then invisible. The command says so when it
happens; `--file-globs '<path or glob>'` is the fix when the prose cannot carry
the paths.

Then tell the user, in one line, what you recorded and where: the command
prints the node id, the path under `.verity/memory/`, and a dashboard link.
They did not agree to it in advance, so say it happened — editing or deleting
that file is how they correct it.

> Durable, hand-curated guidance goes in the preserve region below (it survives
> regeneration) or anywhere OUTSIDE these markers. Everything else between the
> markers is tool-owned and overwritten on each run.

## Housekeeping Turns

When a turn will be pure housekeeping — pulling, installing dependencies,
rebasing, a formatting sweep you are not authoring — declare it BEFORE doing it:

```bash
verity ignore --turn --agent --reason "pulling latest before starting"
```

This skips the review for that turn, which saves the turn Verity would
otherwise spend saying it had nothing to say. Use `--for 30m` instead of
`--turn` when a single piece of housekeeping spans several turns.

**It is a claim about the turn, not a way to silence review.** The declaration
is checked against what the turn actually did: if anything is authored — by you,
by a subagent, or by a shell command that can write files — it voids, the review
runs anyway, and the broken declaration is reported. So declare housekeeping you
are about to do, never work you have already done, and never as a way to get past
a finding. Declarations are budgeted per session and every one is recorded with
its reason.

## Verity settings

Change these only when the user asks. Each command prints what it changed.

- When Verity reviews: `verity config moments turn,commit,push`. Give any of the
  three, or `none`. With no list, it prints the current setting.
- Formal verification at push: `verity config formal push`, or `verity config formal off`.
- The line Verity prints when a turn has nothing new to review: `verity config verbose on`,
  or `verity config verbose off` (the default).
- Project rules, written by Verity from this repository's history and docs:
  `verity standard generate`. It works only for a project with no Standard on the
  service. It writes `.verity/repo-profile.json` and sends nothing without consent.
  Show the user that file. Run the command again with `--yes` only after they agree.
- The rules themselves: run `verity standard pull` first (the file here can be behind
  the team's), edit `.verity/standard.yaml`, then run `verity standard push`.

<!-- verity-memory:preserve -->
<!-- Add binding, hand-curated guidance here; it survives Verity regeneration. -->
<!-- /verity-memory:preserve -->
<!-- verity-memory:end -->
