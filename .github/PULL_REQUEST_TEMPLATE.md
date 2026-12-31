## Summary

<!-- What changes, and why? Link the issue below. -->

Closes #

## How it was tested

<!-- Commands you ran, scenarios you checked, anything you could not test. -->

## AI assistance

<!-- Required: name the tool and model and what it did, or write "none".
     Example: "Claude (Sonnet) drafted the parser and tests; I reviewed, fixed the
     timezone handling and verified every line." Hidden AI use is grounds for rejection. -->

## Checklist

- [ ] Read-only checks pass locally (`uv run ruff format --check && uv run ruff check && uv run mypy && uv run pytest`)
- [ ] Tests cover the change (or a reason is given why none are needed)
- [ ] Docs updated (README, `docs/`, CHANGELOG `[Unreleased]` for user-visible changes)
- [ ] No personal data, real exports, tokens or credentials in the diff
- [ ] I can explain every line of this change and wrote it in my own name (AI tools are not authors)
- [ ] Branch is based on `main` and is not `main` itself
