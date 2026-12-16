# Afterglow

I built this profile around a train crossing a mountain lake at dusk. The same train runs through the contribution calendar. The last strip is a spinning record with an animated equalizer and a small number 10.

## Motion

The mountain generator projects three ridged surfaces into a two-dimensional image. Local slope determines light and snow cover. Distorted samples of the mountains and sky form the lake reflection. Independent layers move the northern lights, sun, birds, ridges, train and trees. A complete still frame is available when the browser requests reduced motion.

Each linked project has its own loop. The turbine uses repeated blade profiles, the Mars illustration combines a rotating texture with a fixed lighting mask, and the dispatch routes cross an isometric city. Moving samples, converging citations and orbital packets illustrate the remaining three projects. The illustrations are conceptual. The ECG trace is synthetic.

## Data

Statistics count public, unarchived repositories that are not forks. The language bar excludes unclassified repositories and names the five most frequent primary languages. The best streak is the longest run of active dates within the displayed period. Each calendar column starts on Sunday. The colors indicate 0, 1–2, 3–4, 5–7 and 8+ contributions. GitHub separately displays its native calendar beneath the profile README and repository area.

## Installation

Review previews first. For deployment, put the contents of this folder at the root of the public shaaunak/shaaunak repository, including .github. Preserve existing files on a separate branch before merging. The README and assets work without Actions. Enable Actions and allow the workflow to push to the default branch for daily updates. Use Run workflow to check the first refresh. Branch protection may require a separate pull request process.

## Editing

Use Python 3.12 from this directory. Edit the ordered records in data/projects.json (slug, title, description, stack). Add a matching entry to the project renderer in art.py when introducing a new repository. Change the introduction in render(). Run these commands before committing.

    python build.py
    python -m unittest -v

Run python build.py --refresh to request the account, repository pages and contribution calendar. Public non-fork, non-archived repositories are indexed with their primary language for editorial review. Selection is manual to keep descriptions accurate. API link checks compare configured paths with the account's returned public URLs. GitHub calendar tooltips supply daily counts, including zeros. These are contributions as displayed publicly, not commit counts. The current day can be partial. A failed fetch or incomplete calendar stops the update before writing. On failure inspect Actions logs, check GitHub availability and compare the current calendar markup with calendar(). Re-run after correcting the cause.

## Preview

    python -m pip install -r requirements-preview.txt
    python -m playwright install chromium
    python preview.py

Set CHROME to an installed Chromium executable if needed. The four PNG files approximate GitHub typography locally at two widths. They are review artifacts and are never loaded by the README. Refresh them manually after design changes. GitHub's image proxy, fonts and viewer theme may affect playback and appearance.

## Optional art rebuild

The normal refresh uses only standard Python and the layers already in data/art/. Install requirements-art.txt to change the underlying illustrations. Run python landscape.py to regenerate the seeded WebP layers. The headings use Space Grotesk Bold outlines. To change the lettering, supply the path to a local Space Grotesk Bold TTF as the argument to lettering.py. Only the precomputed title shapes are needed for routine rebuilds. Run python build.py and the tests after any changes.

To regenerate the video, install both optional requirements files, install Chromium with Playwright, and place FFmpeg on PATH. The preview folder can be omitted from the public repository.

    mkdir -p previews
    python movie.py
