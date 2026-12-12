# Eylül Şahin — Portfolio

Source of [eylulsdesign.com](https://eylulsdesign.com). Plain static site, no build step needed to serve it.

- `index.html`, `pf.js` — home page (intro, timeline, selected works, contact)
- `img/` — home page images (covers, portraits)
- `work/` — case-study pages, shared `case.css` / `case.js`, and their images in `work/img/<project>/`
- `tools/build.py` — regenerates `work/*.html` (`python3 tools/build.py`); `tools/dims.txt` holds image sizes

Images are compressed for the web (JPEG q78 progressive, WebP q76; animated WebPs resized to display size).
To preview locally: `python3 -m http.server` in this folder, then open http://localhost:8000.
