# unwarymouse.github.io

Static site, no build step. `index.html` is the front page; each project has its own folder with an `index.html`. Shared styles are in `style.css`.

- `pipervoices/` - voice samples. The voice list, with each zip's Google Drive file ID, is `pipervoices/voices.js`. After changing `preview/*.wav`, run `python pipervoices/peaks.py`. Each voice can be linked as `pipervoices/#raby` (high-quality variants as `#raby_high`). Previews are named `en_US-<id>-<quality>.wav`.
- `kokorovoices/` - Kokoro voice samples, same layout as `pipervoices/`. The voice list is `kokorovoices/voices.js`; after changing `preview/*.wav`, run `python kokorovoices/peaks.py`.
- `pipertts-sapi5-edition/`, `kokoro-sapi5-edition/`, `yetanotherchatreader/`, `scrcpy_pro/`, `yetanothercaptureutility/`, `zaliagodot/` - app pages, written from each `app.md`. Download buttons link to each app's GitHub repo; installers and zips are not committed.

Link previews use `preview-card.jpg`.
