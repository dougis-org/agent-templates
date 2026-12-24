# Surface Tool Mappings

Choose tools actually available in the current host and session. A capability
that is disabled or missing is not implicitly granted by this table. Use the
shell alternatives only when available and appropriate. For a remote PR,
read files at the reviewed commit or report evidence you could not obtain;
a local search in the wrong checkout is not a substitute.

## Copilot

| Capability | Mapping |
| --- | --- |
| Read / search | `read/readFile`, `search` or workspace search. |
| Command / PR diff | Authorized terminal or GitHub PR read integration. |
| Ticket / PR comments | Configured issue-tracker and GitHub review tools. |
| Sub-agents | `runSubagent` / VS Code agent tool when enabled. |

## Claude Code

| Capability | Mapping |
| --- | --- |
| Read / search | `Read`, `Glob`, `Grep`. |
| Command / PR diff | `Bash` with `git` or `gh`. |
| Ticket / PR comments | Configured tracker and GitHub tools, or `gh`. |
| Sub-agents | `Agent` (called `Task` in older hosts); launch independently. |

## Gemini

| Capability | Mapping |
| --- | --- |
| Read / search | `read_file`, `glob`, `grep_search` when exposed. |
| Command / PR diff | `run_shell_command` with `git` or `gh`. |
| Ticket / PR comments | Configured tracker and GitHub tools, or `gh`. |
| Sub-agents | Use a configured delegate if it can run each persona. |

## Codex

| Capability | Mapping |
| --- | --- |
| Read / search | `exec_command` using `sed`, `rg`, and `git`. |
| Command / PR diff | `exec_command` with `git` or `gh`. |
| Ticket / PR comments | Configured tracker and GitHub tools, or `gh`. |
| Sub-agents | `spawn_agent` and `wait` if enabled; start before waiting. |

## Antigravity

| Capability | Mapping |
| --- | --- |
| Read / search | Workspace tools, or `view_file` / `grep_search`. |
| Command / PR diff | Terminal command facility with `git` or `gh`. |
| Ticket / PR comments | Configured tracker and GitHub tools, or `gh`. |
| Sub-agents | Parallel Agent Manager tasks if exposed to the driver. |

## Devin

| Capability | Mapping |
| --- | --- |
| Read / search | Workspace file/search tools or `exec` with `sed` and `rg`. |
| Command / PR diff | `exec` with `git` or `gh`, or available GitHub tools. |
| Ticket / PR comments | Configured tracker and GitHub tools, or `gh`. |
| Sub-agents | Child sessions via `devin_mcp` when available. |

## Plain CLI / hc / herdr

| Capability | Mapping |
| --- | --- |
| Read / search | Agent runner's file tools, or `sed`, `rg`, and `git show`. |
| Command / PR diff | `git` and, for remote PRs, `gh pr view` / `gh pr diff`. |
| Ticket / PR comments | Runner's tracker integration; `gh` for GitHub. |
| Sub-agents | The underlying agent's parallel delegation if exposed. |

For GitHub, `gh issue view` can retrieve linked issue criteria. Use the
configured provider for non-GitHub tickets; if none is available, use
supplied evidence and record that lookup could not run. For requested
posting, use an inline PR API with the actual reviewed commit and correct
diff side, or a requested review comment with cited finding locations when
inline anchoring is unavailable. Never submit an approval or change request
on the user's behalf.
