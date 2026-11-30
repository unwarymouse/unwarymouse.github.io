# unwarymouse.github.io

Static site, no build step. `index.html` is the front page; each project has its own folder with an `index.html`. Shared styles are in `style.css`.

- `pipervoices/` - voice samples. The voice list, with each zip's Google Drive file ID, is `pipervoices/voices.js`. After changing `preview/*.wav`, run `python pipervoices/peaks.py`. Each voice can be linked as `pipervoices/#raby`.
- `pipertts-sapi5-edition/`, `yetanotherchatreader/` - app pages, written from each `app.md`. Downloads are on Google Drive; installers and zips are not committed.

Link previews use `preview-card.jpg`.
