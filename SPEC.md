# GitHub Issues Registry specification

## Authority

1. The Issue author supplies authenticated GitHub identity.
2. The command body supplies desired state, never actor identity.
3. The canonical branch supplies current resource state.
4. An authorized reviewer approves one immutable revision.
5. The resulting commit and receipt supply publication evidence.

Labels, comments, titles, dashboards, and generated indexes are repairable
projections.

## Resource lifecycle

```text
absent --create--> active --update--> active
active --delete--> deleted --restore--> active
```

Every mutation carries an optimistic precondition. A deleted identity remains
reserved by its tombstone. Rename and ownership transfer require explicit
multi-party protocols and are outside v0.1.

## Request lifecycle

```text
submitted → validated → pending_review → applying → applied
         ↘ failed      ↘ rejected
         ↘ cancelled
```

Re-delivery of one Issue revision is a no-op. Reusing an idempotency key with a
different canonical command is a conflict. Editing a pending Issue creates a
new revision and supersedes the old candidate.

## Canonical revision

An adapter defines its byte canonicalization. The revision hash must include:

- command schema and operation
- repository and Issue identity
- numeric actor ID
- resource identity
- candidate digest/version
- base digest/version/receipt
- normalized command digest

The staged path and approval event must reference that revision.

## Apply transaction

1. Re-fetch current Issue and authorization.
2. Verify the approved body/revision is unchanged.
3. Fetch current canonical branch.
4. Recheck resource preconditions.
5. Materialize the candidate in an isolated workspace.
6. Run policy, security, generation, and test gates.
7. Commit mutation, lifecycle state, request archive, and receipt together.
8. Push without rebasing an already-tested tree.
9. Verify the commit is reachable from the canonical branch.
10. Repair Issue comments/labels from the committed receipt.

## Receipt semantics

A receipt binds one resource version and content digest to:

- submitting numeric GitHub identity
- accepting numeric GitHub identity
- named policy/checks
- prior receipt
- workflow run
- lifecycle status

Historical receipts are append-only. Revocation or deletion appends state; it
does not rewrite the original receipt.

