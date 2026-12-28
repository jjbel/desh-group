# DESH group website

Site of the Devices and System Hetero-integration group, IIT Bombay. Plain HTML, CSS and JavaScript, with no build step.

- `index.html`: all the text, including people and research tracks
- `data/publications.json`: the paper list. Add new papers at the top, then run `python tools/build_publications.py` to update `index.html`. `at` is where Prof. Deshpande was: `iitb`, `hzb`, `imec`, `ibm` or `cea`.
- `FIGURES.md`: source and licence of every image. Update it with each new image.

Preview: `python -m http.server`, then open <http://localhost:8000>.

To publish with GitHub Pages, serve branch `main` from the root folder.

The paper list was built on 2026-12-28 from Google Scholar, OpenAlex and Crossref. It leaves out patents, journal cover pages, datasets, conference abstracts without a DOI, and Scholar entries that could not be confirmed.
