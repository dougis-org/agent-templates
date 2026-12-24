# PR Review Toolkit

Install `pr-review-toolkit/` at the target repository root and copy the
adapter for your host at its corresponding repository-relative path. When
syncing, update the toolkit and the adapters together so they agree on the
driver and report contract. The directory is self-contained; no marketplace
plugin or legacy prompt is required.

## Invoke

Select the `pr-review-toolkit` prompt, skill, command, or workflow exposed by
your host. Give it a PR reference to review a PR; omit it for a working-tree
review. You can optionally give it a ticket reference, request `simplify`,
or explicitly request PR review comments. Nothing is posted by default.

For a plain CLI agent (including a runner launched through `hc` or `herdr`),
start the runner in the target repo and enter:

> Read and follow `pr-review-toolkit/DRIVER.md`. Review this working tree.
> Do not post comments.

Add a PR reference or other options to that prompt as needed. The toolkit
does not provide a standalone shell reviewer; a host executes the driver
instructions using available capabilities. Local review with local evidence
does not need network access. Remote PR and ticket lookups and comment
posting need the corresponding service access.

The six personas are `code`, `tests`, `errors`, `types`, `comments`, and
`simplify`. The driver selects applicable personas, delegates when possible,
and discloses when they ran sequentially in one context. `simplify` is an
explicit opt-in, after the first pass succeeds. It checks complexity and
duplication both in changed code and across related repository code.

- [Driver](DRIVER.md) and [surface tool mappings](TOOL-MAPPINGS.md)
- [Output contract](OUTPUT.md) and [legacy migration](MIGRATION.md)
