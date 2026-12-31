# Cross-repository handoff checklist

Opt in per pull request. The [filled example](handoff-example.md) links one
producer to one consumer through a fixed, public fixture. Local contribution
rules and existing ownership still apply.

## Writer, before any write

- [ ] Read the target repository's contribution, ownership and directory guidance.
  Confirm the current development tip and the exact planning revision.
- [ ] Look for the same LM ID, path or branch in open issues, pull requests and
  work claims. Record one writer. Resolve a collision before editing.
- [ ] Scope the change and list the explicit exclusions, time or resource
  budget, stop condition and recovery owner. Use only public inputs in a
  public handoff. Keep private repository names, logs and URLs out.
- [ ] Choose a dedicated head branch and target `ultimate`. Check the
  authenticated owner, author and committer before publishing.

## Producer and consumer evidence

- [ ] Name both work packages, contract versions and immutable input commits.
  Pin the producer fixture digest and identify the consumer entry point.
- [ ] Preserve the before result. Report the after result, commands, environment,
  skipped checks, artifacts and remaining decision separately.
- [ ] State the measured resource count and its units. Label simulation,
  test transport and synthetic data explicitly. Record unmeasured costs as unknown.
- [ ] Include a reversible action, an owner and the trigger for using it.
  Open a draft for review. A working example confers no release authority.

## Independent reviewer

- [ ] Work from the recorded revisions. Confirm every pin, compare the
  current base and replay the failing and passing cases independently.
- [ ] Remove a dependency revision and the recovery owner from a copy.
  Report **both** omissions. Withhold approval until both are restored.
- [ ] Inspect the diff for inherited templates, workflows or ownership
  changes. Verify the approved scope and public visibility of every link.
- [ ] Record a verdict and remaining decision against the reviewed head.
  Unavailable dependencies, ambiguous ownership or missing evidence stay
  open. A passing checklist never approves the change for the reviewer.

Retire the example by removing its opt-in references. No organization
default needs to be restored.
