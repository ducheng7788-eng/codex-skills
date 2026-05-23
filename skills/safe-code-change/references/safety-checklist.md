# Safe Change Checklist

## Before Editing

- Confirm the workspace root and project type.
- Inspect `git status --short` when changing tracked files.
- Find existing commands in package manifests, Makefiles, task runners, or CI config.
- Search with `rg` for existing patterns before adding new ones.
- Read the smallest useful set of files around the change.

## During Editing

- Keep edits local to the feature or fix.
- Preserve public APIs unless the request requires a breaking change.
- Add comments only for non-obvious behavior or tradeoffs.
- Prefer named helpers over clever inline logic.
- Keep error handling explicit and observable without leaking sensitive details.

## Before Finalizing

- Run targeted verification.
- Re-check `git diff` and `git status --short`.
- Ensure no unrelated user changes were touched.
- Ensure new files belong in the repo and do not include local machine paths or secrets.
- Document residual risks if validation is incomplete.
