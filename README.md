# DESH group website

Plain HTML, CSS and JavaScript.

- `index.html`: the text
- `data/people.json`: members. Photos are square WebP files in `assets/people/`; without one the card shows initials.
- `data/publications.json`: papers, newest first. `at` is where Prof. Deshpande was: `iitb`, `hzb`, `imec`, `ibm` or `cea`.
- `FIGURES.md`: source and licence of every image
- `themes/`: five designs to choose from. Open the site with `?theme=1` to `?theme=5`.

After editing a file in `data/`, run `python tools/build.py`.

Preview with `python -m http.server`, then open <http://localhost:8000>.

GitHub Pages serves branch `main` from the root folder.
