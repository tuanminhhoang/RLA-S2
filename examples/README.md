# Release demonstration

Run this standalone sample without installing Flask or configuring MySQL:

```powershell
python examples/release_demo.py
python examples/release_demo.py --service "MediRun Paris" --json
```

The output is sample data, not a live health check.

Service names normalize repeated spaces, tabs, and line breaks to a single space
so text output stays on one line. A blank service name uses `MediRun`.

The repository's semantic-release configuration recognizes these commit types:

| Change | Commit example | Version increment |
| --- | --- | --- |
| Fix a bug | `fix: handle an empty service name` | Patch, for example `1.0.0` to `1.0.1` |
| Add a compatible option | `feat: add JSON output to the demo` | Minor, for example `1.0.1` to `1.1.0` |
| Make an incompatible change | `feat: make JSON the default output` with a `BREAKING CHANGE:` footer explaining the changed output | Major, for example `1.1.0` to `2.0.0` |

These rows illustrate release rules; they are not a claim that those three
releases have been published. The workflow on `main` creates actual tags and
GitHub releases from releasable commits. See [the release guide](../docs/RELEASING.md).
