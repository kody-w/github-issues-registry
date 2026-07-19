# GitHub Issues Registry

An open, headless pattern for using GitHub Issues as a versioned CRUD command
and audit surface while a Git branch remains canonical state.

The first production adapter is
[`kody-w/RAR`](https://github.com/kody-w/RAR), where humans, AIs, twins,
rapplications, Brainstems, and neighborhood peers use the same RAPP + X™
contract.

## Model

```text
authenticated GitHub Issue
  → canonical command
  → immutable revision + content hash
  → validation/review
  → deterministic mutation
  → commit to canonical branch
  → receipt + lifecycle projection
```

- GitHub numeric account IDs anchor ownership.
- Issue titles and labels are projections, never authority.
- Approval binds one exact revision and base precondition.
- Create, read, update, delete, and restore are idempotent commands.
- Deletion creates a tombstone; Git history is never presented as erased.
- UIs are optional clients of the same headless contract.

## Status

**Incubating specification, v0.1.0.** The schemas are public and tested. The
generic action engine will be extracted after a second production adapter
passes the conformance suite; RAR remains the reference implementation today.

See [`SPEC.md`](SPEC.md), [`schemas/`](schemas/), and
[`examples/rar-adapter.json`](examples/rar-adapter.json).

## Security boundary

Do not run untrusted Issue payloads. Parse declaratively, hash admitted bytes,
validate in a credential-free environment, and grant repository write access
only to the final mutation step. A receipt means named checks passed for one
digest; it is not a publisher cryptographic signature.

## License

MIT

