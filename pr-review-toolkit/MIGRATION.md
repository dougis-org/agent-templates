# Migrate From the Legacy Review Workflow

The toolkit is the portable replacement for
`.github/prompts/review-pr.prompt.md`, `.claude/commands/review-pr.md`, and
`.github/agents/code-review.agent.md`. Switch callers to the new
`pr-review-toolkit` adapter or invoke the driver directly. The legacy
Claude command used the Copilot prompt and its review rules; the new Claude
adapter uses the same driver as other hosts.

## Workflow mapping

- **0. Ticket detection:** Use an explicit or clearly linked ticket, with
  the provider from the tool map.
- **1. Gather context:** Resolve the reviewed diff and version; collect
  OpenSpec and ticket evidence.
- **2. Validate PR metadata:** Resolve scope and target. Repo-specific PR
  hygiene remains with its existing checks.
- **3. Validate acceptance criteria:** Compare the change to applicable
  OpenSpec scenarios and ticket criteria.
- **4. Review code quality:** Run `code` and applicable `errors`, `types`,
  and `comments` personas.
- **5. Check duplication:** Opt into `simplify` for diff-local and
  repository-wide reuse checks.
- **6. Assess complexity:** `simplify` assesses changed logic and complexity
  in related existing code.
- **7. Check test coverage:** Run `tests` when behavior or tests change.
- **8. Validate business logic:** `code` checks changed behavior against
  evidence and relevant callers.
- **9. Generate comments:** Aggregate findings; post only on explicit
  request for a PR.

## Summary mapping

- PR, ticket and AC tables map to `scope`, `criteria`, and `notes`.
- Ratings, counts, duplication/complexity summaries, and detailed comments
  map to evidence-based `findings` and their severity. Praise and
  star ratings are not finding types in the new contract.
- Merge recommendations are not approval or merge actions. Humans and
  required CI still own those gates; `status` only reports completeness.
- Consumers should parse the JSON object under `# PR Review Summary` rather
  than looking for legacy Markdown sections or emoji.
