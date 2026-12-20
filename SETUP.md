# Profile maintenance

The profile repo is RaisyaSam/RaisyaSam. GitHub displays README.md from the default branch. The draft is local. Keep all relative paths intact when reviewing it. No Pages deployment or credentials are required.

## Review locally

From the repository root, use Python 3.12 and a disposable environment.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install duckdb==1.4.4
.venv/bin/python investigation/check.py
.venv/bin/python design/draw.py
git diff --check
```

You can also run investigation/case.sql directly in DuckDB, then execute investigation/recover.sql twice in that same session. Inspect the controls and exceptions views after each run. The small fixture has an intentionally different total from SettleTrace.

The read-only workflow checks that README SQL matches the executed query, verifies both discrepancies and replays the repair twice. It also tests an orphan payout. The job only runs on pushes and pull requests and never edits the profile. The SettleTrace workflow link points at live results without a badge service or scheduled commits.

## Artwork

The existing square illustration is assets/master.png. The avatar.jpg is the GitHub crop source. The transparent cutout.png is a separately illustrated version. The compact mark.svg and theme SVGs can be regenerated with design/draw.py. The profile uses a static illustration for reduced motion or missing theme information. If animation is suppressed by an image proxy, the workstation and all five labelled stages remain visible. No source photograph is included.

## After owner approval

Review the file list before publishing. Push the reviewed branch to the profile repository and open a pull request against main. Inspect the rendered README on GitHub in both themes and test each disclosure. Confirm the reconciliation workflow passes. Merge only after review and inspect the public profile at phone width. If GitHub's image proxy suppresses motion, use the included still.svg as the universal fallback. Profile settings, repository descriptions and pin order are separate from README changes.
