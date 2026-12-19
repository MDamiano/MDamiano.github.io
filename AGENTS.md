# Static portfolio

Serve the repository root as static files. Keep `.nojekyll`. For local preview, use
`python3 -m http.server 8765 --bind 127.0.0.1` in a clean checkout. Never publish a local server.

Preserve the public URLs, shared styles, full-color portrait, accessible spectrum details,
5-second alternation, and model coordinates. The nine pages are standalone HTML.
For shared changes, update each affected page and `.site/publications.template.html`.
Keep `feed.xml`, article metadata, navigation, the footer and project listings in sync
when editing guides. Keep the feed's existing IDs and publication times.

## Publications

The only data source is `.site/publications.json`. Preserve citation keys, primary and
additional links, section order, and the current byline conventions. Edit the template
for layout changes, never the generated page or BibTeX by hand. Run from the root:

```sh
python3 -I -S .site/update_publications.py
python3 -I -S .site/update_publications.py --check
python3 -I -S .site/test_site.py
```

No third-party Python modules are needed. Commit the source together with the changed
outputs (`publications/index.html` and/or `damiano.bib`). An h-index change must not
change the bibliography. Verify the public page and both downloads after a release.
Use Git history for the previous template-based implementation. Keep private material
out of this public repository, including dot directories.
