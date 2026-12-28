# PR Review Output Contract

Emit the exact heading `# PR Review Summary` followed by a single fenced
`json` object. Do not put a second summary or additional JSON blocks in
the report. Consumers parse the object, not the ordering of keys or
individual items. Use empty arrays rather than omitting empty fields.

## Report fields

| Key | Contract |
| --- | --- |
| `scope` | Object with `kind` and `reference` fields. |
| `base_revision` | Reviewed baseline revision string, or `null`. |
| `head_revision` | Reviewed head revision string, or `null`. |
| `execution_mode` | `parallel_subagents`, `sequential_fallback`, `not_run`. |
| `status` | `complete` or `incomplete`; completeness is not approval. |
| `selected_aspects` | Array of unique selected persona names. |
| `completed_aspects` | Array of completed names; a subset of selected names. |
| `criteria` | Array of acceptance-criteria results. |
| `findings` | Array of findings retained after filtering and deduplication. |
| `notes` | Array of messages explaining selection, limits, or posting status. |

Set scope `kind` to `working_tree` or `pr`. Use the target repo and baseline
for the local `reference` string when known; for a PR use its URL when
available or the requested reference. If scope could
not be resolved, retain the input reference and set `status` to
`incomplete` and `execution_mode` to `not_run`.

Always include both revision fields. For a PR, use the full commit IDs of
the diff's merge base and reviewed PR head, respectively. For a local
working-tree review against `HEAD`, use `HEAD` and `working-tree`. Use
`null` for each unavailable or inapplicable revision, preserving any
revision that was resolved.

Each criteria result is an object with string fields `source` (`openspec`
or `ticket`), `reference` (artifact path and scenario or ticket and
criterion), `status` (`met`, `partial`, `unmet`, or `unverified`), and
`evidence` (concrete evidence or the reason none was available).

## Finding fields

- `aspect`: which selected and completed reviewer produced the observation.
- `location`: target-repository relative changed-file `path:line` (one-based
  line). Use the reviewed head for PR additions, the merge base for PR
  deletion-side findings, the working tree for local additions, and `HEAD`
  for local deletion-side findings; note deletion-side evidence in `issue`.
- `severity`: a severity band.
- `confidence`: integer confidence percentage from 0 to 100 before filtering.
- `issue`: concrete issue and its impact, with supporting evidence when needed.
- `fix`: concrete improvement, not instructions to apply the change yourself.

Minimum confidence: 80.
Severity bands: `blocking`, `warning`, `suggestion`.

Blocking findings prevent a recommended merge, warnings should be addressed
or consciously deferred, and suggestions are optional. Filter lower
confidence and out-of-scope findings before reporting or publishing. Report
incomplete coverage in `notes`; do not present an incomplete run as clean.

## Examples

### complete with findings

````markdown
# PR Review Summary

```json
{
  "scope": {"kind": "pr", "reference": "example/project#12"},
  "base_revision": "0123456789abcdef0123456789abcdef01234567",
  "head_revision": "abcdef0123456789abcdef0123456789abcdef01",
  "execution_mode": "parallel_subagents",
  "status": "complete",
  "selected_aspects": ["code", "tests", "errors"],
  "completed_aspects": ["code", "tests", "errors"],
  "criteria": [
    {
      "source": "openspec",
      "reference": "openspec/changes/import/specs/import/spec.md: Retry",
      "status": "unmet",
      "evidence": "src/import.py:24 terminates on the first transient failure."
    }
  ],
  "findings": [
    {
      "aspect": "errors",
      "location": "src/import.py:24",
      "severity": "warning",
      "confidence": 95,
      "issue": "The first transient read failure aborts the entire import.",
      "fix": "Use the existing retry helper for transient read failures."
    }
  ],
  "notes": ["Selected tests and errors because failure behavior changed."]
}
```
````

### complete without findings

````markdown
# PR Review Summary

```json
{
  "scope": {"kind": "working_tree", "reference": "example/project worktree"},
  "base_revision": "HEAD",
  "head_revision": "working-tree",
  "execution_mode": "sequential_fallback",
  "status": "complete",
  "selected_aspects": ["code"],
  "completed_aspects": ["code"],
  "criteria": [],
  "findings": [],
  "notes": ["Sub-agents unavailable; ran code in this context.", "Empty diff."]
}
```
````

### scope resolution failure

````markdown
# PR Review Summary

```json
{
  "scope": {"kind": "pr", "reference": "example/project#12"},
  "base_revision": null,
  "head_revision": null,
  "execution_mode": "not_run",
  "status": "incomplete",
  "selected_aspects": [],
  "completed_aspects": [],
  "criteria": [],
  "findings": [],
  "notes": ["The PR diff could not be read; no reviewers were dispatched."]
}
```
````
