# Renovate and semantic-release

This repository uses Renovate to propose dependency updates and semantic-release
to create Git tags, release notes, and GitHub releases. The application remains
Python/Flask; Node.js is needed only for the release tooling.

## What was added

| File | Purpose |
| --- | --- |
| `renovate.json` | Enables recommended dependency updates with conventional commit messages, up to five open PRs, and manual merging. Flask and Werkzeug updates are grouped to help keep them compatible. |
| `.releaserc.json` | Releases from `main` with tags such as `v1.0.1`. Uses commit analysis, release notes, and GitHub publishing. |
| `.github/workflows/release.yml` | Checks pull requests and pushes; publishes a release from `main` only after checks pass. |
| `package.json` and `package-lock.json` | Pin the release tooling and its dependency tree. The private package is used for automation. |
| `.nvmrc` | Selects Node.js 24.16.0 for local use and CI. |

The workflow installs the Python requirements, runs `pip check`, compiles the
Python files, and imports the Flask app to list its routes. These are startup and
dependency checks; they do not exercise MySQL or the complete delivery planning
flow. CI uses Python 3.11 and does not need a database password or a local `.env`.

Releases use the automatic `GITHUB_TOKEN` with `contents: write` in the release
job. No personal access token, npm token, or PyPI token is required. The configured
plugins publish GitHub releases only. Automated issue comments and release labels
are disabled.

## 1. Push the configuration

From the repository root, review the files, then commit and push:

```powershell
git diff
git add .gitignore .nvmrc .releaserc.json renovate.json package.json package-lock.json .github/workflows/release.yml README.md docs/RELEASING.md
git commit -m "feat(ci): add automated dependency updates and GitHub releases"
git push origin main
```

The `feat:` setup commit gives semantic-release a releasable commit. With no
existing version tags, the first successful run creates `v1.0.0`. A commit titled
only `ci:`, `chore:`, or `docs:` would not normally trigger a release.

If `main` requires pull requests, push the same commit on a branch and merge a
pull request instead. When squash merging, keep the conventional commit title in
the final commit.

Open [GitHub Actions](https://github.com/tuanminhhoang/RLA-S2/actions), select
**Verify and release**, and wait for both jobs to succeed. Check the
[Releases page](https://github.com/tuanminhhoang/RLA-S2/releases) for `v1.0.0`.

If Actions is disabled, a repository administrator must enable it. A permission
failure creating a tag or release means the administrator needs to check Actions
policies and any rules that restrict tag creation. The workflow requests its own
write permission, so a new secret is not the usual fix.

## 2. Enable Renovate and get real update PRs

For this assignment, Renovate CLI 44.0.0 was run in self-hosted mode using the
existing GitHub login. It created [PR #1](https://github.com/tuanminhhoang/RLA-S2/pull/1)
and [PR #2](https://github.com/tuanminhhoang/RLA-S2/pull/2). These are genuine
Renovate-generated updates; their PR author is the account used to run the CLI.
The hosted GitHub App is an alternative for future scheduled runs:

1. Open [the Renovate GitHub App](https://github.com/apps/renovate).
2. Install or configure it for the account that owns this repository. Choose
   **Only select repositories**, then select **RLA-S2**. A repository owner or
   administrator may need to do this.
3. Wait for Renovate to scan `main`. If it opens a **Configure Renovate** onboarding
   PR, review and merge that PR first. The existing configuration may allow it to
   proceed directly to update PRs.
4. Open [Pull requests](https://github.com/tuanminhhoang/RLA-S2/pulls) and verify
   that Renovate has opened actual dependency update PRs. An onboarding PR alone
   does not demonstrate dependency updates.
5. Review the proposed changes and CI results before merging. Keep links to the
   update PRs for the assignment. Open PRs also demonstrate that the bot ran.

Renovate can detect the Python pins in `requirements.txt`, the release tools in
`package.json`, GitHub Actions versions, and `.nvmrc`. The configuration does not
limit updates to a weekly schedule or automatically merge PRs. If nothing appears,
check the app's repository selection and its Dependency Dashboard issue, if one
was created. Grouping Flask and Werkzeug helps their updates stay together, but
their actual compatibility still needs review.

## 3. Produce a patch, a minor, and a major release

After `v1.0.0` exists, implement and release a real change of each type. Push or
merge each change separately and wait for its release to finish before the next
one. If several types are pushed together, semantic-release chooses the highest
version increment and creates a single release.

| Required update | Example commit | Expected tag after the preceding step |
| --- | --- | --- |
| Patch: fix an existing bug | `fix: correct delivery date validation` | `v1.0.1` |
| Minor: add a compatible feature | `feat: add a delivery search filter` | `v1.1.0` |
| Major: change existing behavior incompatibly | A commit with a `BREAKING CHANGE:` footer, as shown below | `v2.0.0` |

These examples are suggestions for future work. The setup does not implement
these application changes. Extra releases, such as dependency updates merged in
between, may change the exact version numbers.

For the patch, after fixing and checking the bug:

```powershell
git add <changed-files>
git commit -m "fix: correct delivery date validation"
git push origin main
```

For the minor, after adding and checking the feature:

```powershell
git add <changed-files>
git commit -m "feat: add a delivery search filter"
git push origin main
```

For the major, after implementing and documenting a real breaking change:

```powershell
git add <changed-files>
git commit -m "feat: require explicit planning dates" -m "BREAKING CHANGE: Planning requests must include a date; the implicit current-week default has been removed."
git push origin main
```

Replace `<changed-files>` and the messages with the actual changes. Include a
migration note for the major release. Keep the `BREAKING CHANGE:` footer in the
final merged commit if you use a squash merge. The default parser configured here
uses that footer to recognize a major release.

## 4. Verify and submit

- [x] The repository is public.
- [x] Renovate opened dependency update PRs #1 and #2.
- [x] The initial `v1.0.0` release exists.
- [x] Patch release `v1.1.1` has its Git tag and GitHub release.
- [x] Minor release `v1.1.0` has its Git tag and GitHub release.
- [x] Major release `v2.0.0` has its Git tag and GitHub release.
- [x] The corresponding **Verify and release** workflow runs passed.

Submit: <https://github.com/tuanminhhoang/RLA-S2>

## Local preview

With Node.js from `.nvmrc` installed:

```powershell
npm ci --ignore-scripts
npm run release:dry-run
```

A dry run previews the version and release notes without creating tags or releases.
It still requires remote Git access and GitHub authentication to verify publishing
permissions. Use your normal local GitHub authentication; do not put tokens in
tracked files. Local uncommitted changes are not analyzed as release commits.

You can rerun **Verify and release** manually from the Actions page on `main`.
It creates a new release only when there are unreleased commits that warrant one.

## Dependency audit at setup

The release tooling install reported 35 moderate npm audit findings, with no high
or critical findings. These trace to `glob` and `minimatch` in the bundled npm
publishing dependency tree. The npm publishing plugin is not enabled in this
project. The audit suggested a major downgrade rather than a compatible fix, so
the setup keeps the current Node-compatible semantic-release 25 version. Recheck
`npm audit` when updating the tooling; avoid applying `npm audit fix --force`
without reviewing the resulting version changes.

## References

- [Renovate installation and onboarding](https://docs.renovatebot.com/getting-started/installing-onboarding/)
- [Renovate pip requirements support](https://docs.renovatebot.com/modules/manager/pip_requirements/)
- [semantic-release commit messages and release steps](https://semantic-release.org/intro/)
- [semantic-release configuration](https://semantic-release.org/usage/configuration/)
