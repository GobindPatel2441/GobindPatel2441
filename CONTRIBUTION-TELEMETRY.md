# Live GitHub Contribution Matrix

The README contribution matrix is generated from GitHub's public contribution calendar for
`GobindPatel2441`. GitHub Actions refreshes the data and SVGs daily, then commits updated
assets and a new image URL version to the profile repository.

## Automatic refresh

Workflow: `.github/workflows/update-profile-telemetry.yml`

- Scheduled daily at 00:17 UTC (05:47 India Standard Time).
- Can be run manually from **Actions → Refresh GitHub Contribution Visualizations → Run workflow**.
- Regenerates both dark and light SVGs.
- Updates README image URL versions to avoid stale GitHub image-proxy cache.
- Commits only when generated files change.

## If automatic updates stop

1. Open the profile repository's **Actions** tab.
2. Select **Refresh GitHub Contribution Visualizations**.
3. Choose **Run workflow** and run it on `main`.
4. If the workflow cannot push, open **Settings → Actions → General → Workflow permissions**
   and enable **Read and write permissions**.
5. Confirm the workflow is enabled and `main` is the repository's default branch.

GitHub may automatically disable scheduled workflows in public repositories after 60 days
without repository activity. A manual run re-enables the schedule. Scheduled runs can also
be delayed during periods of high GitHub Actions load.

## Data accuracy

- Daily contribution levels come from GitHub's public contribution calendar.
- The headline total is read separately from GitHub's own “contributions in the last year”
  heading. It is not inferred from the number of active days.
- If GitHub changes its page markup, returns incomplete data, or the calendar is stale, the
  updater fails instead of replacing the last known-good SVGs with misleading data.
- This is a scheduled refresh, not an instantaneous browser-side feed. New activity appears
  after the next successful workflow run.
