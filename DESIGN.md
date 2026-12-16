# Profile design

The moving alpine skyline, train, aurora, seven project scenes and spinning record are self-contained SVG images. The record is silent. The scenes have opaque backgrounds and work against both GitHub themes. Motion runs when the browser reports no reduced-motion preference. Each still frame is complete. The train follows the contribution calendar. The drawings are illustrative, not experimental results.

The largest file is the layered alpine header. To preserve the full artwork, each SVG has a 1 MB budget. The generator embeds WebP layers from data/art and Space Grotesk lettering outlines from data/letters.json. The daily build requires only standard Python. To regenerate the layers, install requirements-art.txt and run python landscape.py. To regenerate the lettering, run python lettering.py with a local Space Grotesk Bold TTF path. Rebuild and test after changes.

## Editing

Edit the prose in build.py, the project records in data/projects.json and data/more.json, and the drawings in art.py. Use Python 3.12 from the repository root.

    python build.py
    python -m unittest -v

## Optional analytics

Set "show_analytics" to false in data/settings.json and rebuild to hide both activity sections. Restore true and rebuild to show them. The cached public data stays in the repository either way. GitHub controls its own calendar separately.

The repository count excludes forks and archives. Language totals count classified repositories by primary language, showing up to five languages. The streak is the longest run of consecutive active dates in the public calendar window. Each column starts on Sunday. The colors represent 1–2, 3–4, 5–7 and 8 or more contributions. Neutral squares indicate zero.

## Refresh and preview

Run python build.py --refresh to fetch public repository metadata and daily counts. A partial response or a missing featured repository aborts the refresh. The scheduled workflow tests the result before committing changes. It requires permission to write repository contents.

Install requirements-preview.txt and run python -m playwright install chromium followed by python preview.py for local desktop and phone screenshots. The preview approximates GitHub styling. Set CHROME to use an existing Chromium executable.
