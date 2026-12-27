# Branch & Commit Guidance (Shared)

Use this include for both planning and work prompts to keep conventions DRY.

## Branch Naming
`<prefix>` is the agent harness doing the work:

- Claude Code → `cc`
- OpenCode → `oc`
- Antigravity → `ag`
- Devin → `devin`
- Codex → `codex`
- Copilot → `copilot`

Format:
```
<prefix>/<issue-key>-short-kebab-summary
```
Rules:

- `<issue-key>` is the lowercase Jira key (`tools-7`) or `gh-<number>` for a
  GitHub issue; with no issue, use `no-ticket`
- `hotfix/<slug>` is also accepted
- Lowercase, kebab-case summary (omit stop-words, truncate total length ≲ 60 chars)
- Reuse the SAME branch for plan + implementation
- If branch exists remotely only: `git fetch origin && git switch <branch>`
- If absent: `git switch -c <branch>`

## Commit Requirements

**Refer to `.github/prompts/includes/signed-commits-requirement.md` for commit signing requirements.**

Conventional commit types commonly used:
- `feat`: new end‑user or API capability
- `fix`: bug fix
- `chore`: infra / build / prompt / non-runtime change
- `refactor`: internal restructure (no behavior change)
- `docs`: documentation only
- `test`: test-only additions

Scope guidance:
- Use the smallest logical component (`cache`, `api`, `schema`, `prompt`, etc.)
- Omit scope if unclear or cross-cutting.

Summary style:
- Present tense imperative ("add X", "refactor Y")
- No trailing period; ≤ 72 chars

Examples:
```
feat(api): #214 add payload eviction endpoint
fix(cache): #219 prevent stale hit after TTL expiry
chore(prompt): #240 streamline work-ticket instructions
```

## Commit Hygiene
- One logical concern per commit (squash before PR if noisy)
- Never commit broken build or failing tests
- Prefer adding tests in SAME commit as new behavior

## Push & PR
```
git push -u origin <prefix>/<issue-key>-short-kebab-summary
```
Open PR referencing GitHub issue and plan file; include risk, rollout, test evidence.
