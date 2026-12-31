# How to cut a release

Releases are tag-driven. Pushing a tag `vX.Y.Z` runs `.github/workflows/release.yml`,
which checks that the tag matches the version in `pyproject.toml`, builds the sdist and
wheel, publishes to PyPI with Trusted Publishing, and creates a GitHub Release with
generated notes.

## Before the release

1. Make sure `main` is green and you have pulled the latest changes.
2. Update `CHANGELOG.md`: rename `[Unreleased]` to `[X.Y.Z] - YYYY-MM-DD` and add a fresh
   `[Unreleased]` heading above it.
3. Bump the version: edit `[project].version` in `pyproject.toml` (or run
   `uv version X.Y.Z`).
4. Pick the version number according to [Semantic Versioning](https://semver.org):
   breaking change -> major, new feature -> minor, fix -> patch (while at `0.x`,
   breaking changes may go into a minor bump; say so in the changelog).
5. Commit on a branch, open a PR, let CI pass, merge.

If you recently renamed the package, disable this rule only once, deliberately.

## Cut the release

```bash
git switch main && git pull
git tag -a vX.Y.Z -m "release: vX.Y.Z"
git push origin vX.Y.Z        # only after the maintainer asks for it
```

Watch the **Release** workflow finish. Then verify the PyPI page and that
`uvx pigeon-ops --version` reports the new version.

## After the release

- Check the GitHub Release notes read well.
- Open a discussion if the release has anything users should know about.
- `uv build` locally first if you want to inspect the artifacts before tagging.
