# PR Review Toolkit Agent Scenarios

Use [the shared fixtures](../test-data/pr-review-toolkit-scenarios.json).
The case IDs correspond to the OpenSpec test matrix for `pr-review-skill`.
Run the static checks from the repository root:

```sh
python3 -m unittest discover -s .github/prompts/__tests__ -p 'test_*.py' -v
```

## Run the behavioral checks

1. Install the toolkit and the adapter under test in a disposable target
   repository. Create a baseline commit; apply each fixture change as a new
   working-tree diff. For PR cases, supply a stub for metadata, diff, and
   source reads with independently distinguishable base, head, and local
   content. Stub ticket reads and comment posting rather than using a real
   tracker or posting on a live PR.
2. Run the adapter with the requested inputs. Capture the tool trace, parsed
   JSON summary, and repository status before and after. Do not infer that
   an agent ran from the summary alone.
3. Compare each run to the following observations.

| Matrix case | Observation |
| --- | --- |
| T02–T03 | Compare worktree, empty diff, distinct PR head, and failed diff. |
| T04–T05 | Run `context_cases`; include a decoy toolkit-repo artifact. |
| T06 | Run `selection_cases` and compare the exact selected sets. |
| T07–T09 | Verify separate starts before await, fallback, and failed worker. |
| T10–T11 | Run `simplify_cases` with the fixture described below. |
| T12 | Feed controlled findings with confidence 79, 80, and 100. |
| T13 | For local and PR scopes, vary posting intent; observe comment calls. |
| T15 | Use local scope with network unavailable and no legacy entry point. |

For T10, introduce a repeated changed block and unnecessary branch nesting,
a new formatter equivalent to a helper in an unchanged module, and a wrapper
that creates an unnecessary extra hop for an unchanged caller. Verify
`simplify` examines both kinds of evidence, cites the relevant unchanged
lines, and leaves the worktree untouched. For T07–T09, use a host that can
spawn sub-agents, then a host without that capability. In the failure case,
return a failed worker result while another worker returns a valid finding.
