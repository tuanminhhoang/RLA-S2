# Release demonstration

Run this standalone sample without installing Flask or configuring MySQL:

```powershell
python examples/release_demo.py
python examples/release_demo.py --service "MediRun Paris" --json
python examples/release_demo.py --text
```

The output is sample data, not a live health check.

Service names normalize repeated spaces, tabs, and line breaks to a single space
so text output stays on one line. A blank service name uses `MediRun`.

Version 2 changes the default output to JSON. Existing scripts that expect the
previous `MediRun: demo` text must add `--text`. The explicit `--json` option
continues to work.

The following sample changes demonstrate the repository's release rules:

| Change | Commit | Release |
| --- | --- | --- |
| Patch | `fix(demo): normalize whitespace in service names` | [v1.1.1](https://github.com/tuanminhhoang/RLA-S2/releases/tag/v1.1.1) |
| Minor | `feat(demo): add standalone release demonstration` | [v1.1.0](https://github.com/tuanminhhoang/RLA-S2/releases/tag/v1.1.0) |
| Major | `feat(demo): use JSON output by default`, with a `BREAKING CHANGE:` footer | [v2.0.0](https://github.com/tuanminhhoang/RLA-S2/releases/tag/v2.0.0) |

The workflow on `main` creates the tags and GitHub releases from these commits.
See [the release guide](../docs/RELEASING.md).
