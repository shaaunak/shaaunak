# Profile design

The header uses a mountain contour. Each project has a distinct line study. The drawings illustrate the subject and contain no experimental results. The lines draw once, and a reduced-motion preference leaves the final frame visible. Both themes use neutral surfaces and one warm accent.

## Editing

Edit the prose in build.py, the project records in data/projects.json and data/more.json, and the drawings in art.py. Use Python 3.12 from the repository root.

    python build.py
    python -m unittest -v

## Optional analytics

Set "show_analytics" to false in data/settings.json and rebuild to hide both activity sections. Restore true and rebuild to show them. The cached public data stays in the repository either way. GitHub controls its own calendar separately.

The repository count excludes forks and archives. Language totals count classified repositories by primary language, showing up to five languages. The streak is the longest run of consecutive active dates in the public calendar window. Each column starts on Sunday. The accent shades represent 1–2, 3–4, 5–7 and 8 or more contributions. Neutral squares indicate zero.

## Refresh and preview

Run python build.py --refresh to fetch public repository metadata and daily counts. A partial response or a missing featured repository aborts the refresh. The scheduled workflow tests the result before committing changes. It requires permission to write repository contents.

Install requirements-preview.txt and run python -m playwright install chromium followed by python preview.py for local desktop and phone screenshots. The preview approximates GitHub styling. Set CHROME to use an existing Chromium executable.
